#!/usr/bin/env python3
# Copyright (C) 2019 University of Pittsburgh.
#
# This library is free software; you can redistribute it and/or
# modify it under the terms of the GNU Lesser General Public
# License as published by the Free Software Foundation; either
# version 2.1 of the License, or (at your option) any later version.
#
# This library is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
# Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public
# License along with this library; if not, write to the Free Software
# Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
# MA 02110-1301  USA

"""
The main causal-cmd application entry point.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

import sys
import logging
from pathlib import Path
from typing import List, Optional, TextIO

from .args import clean, has_long_param
from .cmd_params import CmdParams
from .cmd_parser import parse, create_parser
from .cmd_args import CmdArgs
from .exceptions import CmdParserException, AlgorithmRunException, ValidationException
from .data.data_validations import validate
from .tetrad.tetrad_runner import TetradRunner
from .tetrad.tetrad_algorithms import TetradAlgorithms
from .tetrad.tetrad_scores import TetradScores
from .tetrad.tetrad_independence_tests import TetradIndependenceTests
from .util.datetime_util import print_now
from .util.word_util import to_yes_or_no
from .util.graph_io import write_as_txt, write_as_json


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Help message footer
FOOTER = "Use --help for guidance list of options.  Use --help-all to show all options."

# Global flag for experimental features
show_experimental = False


def get_version() -> str:
    """Get the application version."""
    return "1.0.0"


def show_help_with_parser() -> None:
    """Show help using the argparse parser."""
    parser = create_parser()
    parser.print_help()


def show_algorithms_and_descriptions() -> None:
    """Show available algorithms with descriptions."""
    algorithms = TetradAlgorithms.get_instance()
    print("Available Algorithms:")
    print("=" * 40)
    
    for name in algorithms.get_algorithm_names():
        algo_info = algorithms.get_algorithm(name)
        if algo_info:
            print(f"  {algo_info.name:12} - {algo_info.description}")
    print()


def show_scores_and_descriptions() -> None:
    """Show available scores with descriptions."""
    scores = TetradScores.get_instance()
    print("Available Scores:")
    print("=" * 40)
    
    for name in scores.get_score_names():
        score_info = scores.get_score(name)
        if score_info:
            print(f"  {score_info.name:12} - {score_info.description}")
    print()


def show_tests_and_descriptions() -> None:
    """Show available independence tests with descriptions."""
    tests = TetradIndependenceTests.get_instance()
    print("Available Independence Tests:")
    print("=" * 40)
    
    for name in tests.get_test_names():
        test_info = tests.get_test(name)
        if test_info:
            print(f"  {test_info.name:12} - {test_info.description}")
    print()


def write_out_parameters(cmd_args: CmdArgs, output: TextIO) -> None:
    """
    Write out the command-line parameters and arguments to output stream.
    
    Args:
        cmd_args: Command-line parameters and arguments
        output: Output stream writer
    """
    algo_class = cmd_args.get_algorithm_class()
    ind_test_class = cmd_args.get_test_class()
    score_class = cmd_args.get_score_class()
    
    algo_name = TetradAlgorithms.get_instance().get_name(algo_class) if algo_class else None
    test_name = TetradIndependenceTests.get_instance().get_name(ind_test_class) if ind_test_class else None
    score_name = TetradScores.get_instance().get_name(score_class) if score_class else None
    
    output.write("=" * 80 + "\n")
    output.write(f"{algo_name or 'Causal Discovery'} ({print_now()})\n")
    output.write("=" * 80 + "\n")
    
    output.write("\nRuntime Parameters\n")
    output.write("-" * 80 + "\n")
    output.write(f"number of threads: {cmd_args.num_of_threads}\n")
    
    if cmd_args.dataset_files:
        data_files = ",".join(f.name for f in cmd_args.dataset_files)
        delimiter = cmd_args.delimiter.get_name() if cmd_args.delimiter else "tab"
        quote_char = cmd_args.quote_char if cmd_args.quote_char else "none"
        missing = cmd_args.missing_value_marker if cmd_args.missing_value_marker else "none"
        comment = cmd_args.comment_marker if cmd_args.comment_marker else "none"
        
        output.write("\nDataset\n")
        output.write("-" * 80 + "\n")
        output.write(f"file: {data_files}\n")
        output.write(f"header: {'yes' if cmd_args.has_header else 'no'}\n")
        output.write(f"delimiter: {delimiter}\n")
        output.write(f"quote char: {quote_char}\n")
        output.write(f"missing marker: {missing}\n")
        output.write(f"comment marker: {comment}\n")
    
    if cmd_args.knowledge_file:
        output.write("\nKnowledge\n")
        output.write("-" * 80 + "\n")
        output.write(f"file: {cmd_args.knowledge_file.name}\n")
    
    output.write("\nAlgorithm Run\n")
    output.write("-" * 80 + "\n")
    if algo_name:
        output.write(f"algorithm: {algo_name}\n")
    if test_name:
        output.write(f"test of independence: {test_name}\n")
    if score_name:
        output.write(f"score: {score_name}\n")
    
    output.write("\nAlgorithm Parameters\n")
    output.write("-" * 80 + "\n")
    for k, v in cmd_args.parameters.items():
        output.write(f"{k}: {to_yes_or_no(v)}\n")
    
    output.write("\n\n")


def run_tetrad(cmd_args: CmdArgs) -> None:
    """
    Run Tetrad algorithm.
    
    Args:
        cmd_args: Command-line parameters and argument values
        
    Raises:
        AlgorithmRunException: When algorithm fails to run
        ValidationException: When data validation fails
        IOError: When unable to read or write file
    """
    out_dir = cmd_args.out_directory
    prefix = cmd_args.file_prefix
    out_txt_file = out_dir / f"{prefix}_out.txt"
    
    # Create output directory if it doesn't exist
    out_dir.mkdir(parents=True, exist_ok=True)
    
    # Remove previous files
    if out_txt_file.exists():
        out_txt_file.unlink()
    
    with out_txt_file.open('w', encoding='utf-8') as output:
        write_out_parameters(cmd_args, output)
        
        if not cmd_args.is_skip_validation():
            validate(cmd_args, output)
            output.write("\n")
        
        tetrad_runner = TetradRunner(cmd_args)
        tetrad_runner.run_algorithm(output)
        output.write("\n")
        output.write("=" * 80 + "\n")
        
        graphs = tetrad_runner.get_graphs()
        for i, graph in enumerate(graphs):
            if i > 0:
                output.write("-" * 80 + "\n")
            
            # Apply graph manipulations
            graph = tetrad_runner.manipulate_graph(graph)
            
            # Write graph representation
            output.write(str(graph).strip() + "\n")
            
            # Write JSON graph if requested
            if cmd_args.is_json_graph():
                filename = f"{prefix}_graph_{i}.json" if i > 0 else f"{prefix}_graph.json"
                out_graph_file = out_dir / filename
                
                if out_graph_file.exists():
                    out_graph_file.unlink()
                
                write_as_json(graph, out_graph_file)


def main(args: Optional[List[str]] = None) -> None:
    """
    Main executable method.
    
    Args:
        args: Command-line arguments (if None, uses sys.argv[1:])
    """
    global show_experimental
    
    if args is None:
        args = sys.argv[1:]
    
    args = clean(args)
    
    show_experimental = has_long_param(args, CmdParams.EXPERIMENTAL)
    
    try:
        if has_long_param(args, CmdParams.HELP):
            show_help_with_parser()
        elif has_long_param(args, CmdParams.HELP_ALL):
            show_help_with_parser()
        elif (has_long_param(args, CmdParams.HELP_ALGO_DESC) or
              has_long_param(args, CmdParams.HELP_SCORE_DESC) or
              has_long_param(args, CmdParams.HELP_TEST_DESC)):
            if has_long_param(args, CmdParams.HELP_ALGO_DESC):
                show_algorithms_and_descriptions()
            if has_long_param(args, CmdParams.HELP_SCORE_DESC):
                show_scores_and_descriptions()
            if has_long_param(args, CmdParams.HELP_TEST_DESC):
                show_tests_and_descriptions()
        elif has_long_param(args, CmdParams.VERSION):
            print(get_version())
        else:
            # Parse command line arguments and run the algorithm
            try:
                cmd_args = parse(args)
            except CmdParserException as e:
                print(f"Error parsing command-line arguments: {e}", file=sys.stderr)
                show_help_with_parser()
                sys.exit(1)
            
            if cmd_args is None:
                sys.exit(1)
            
            run_tetrad(cmd_args)
            
    except (AlgorithmRunException, ValidationException) as e:
        print(f"Error: {e}", file=sys.stderr)
        logger.error("", exc_info=True)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        logger.error("", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()