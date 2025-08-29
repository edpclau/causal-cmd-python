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
The module cmd_parser handles parsing command-line arguments.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

import argparse
from pathlib import Path
from typing import List, Optional

from .cmd_args import CmdArgs
from .cmd_params import CmdParams
from .data_types import DataTypes
from .delimiters import Delimiters
from .exceptions import CmdParserException
from .tetrad.tetrad_algorithms import TetradAlgorithms
from .tetrad.tetrad_scores import TetradScores
from .tetrad.tetrad_independence_tests import TetradIndependenceTests


def create_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Causal-cmd-python: A Python command-line tool for causal discovery algorithms",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --dataset data.csv --algorithm pc --out results/
  %(prog)s --dataset data.csv --algorithm ges --score bic --out results/
  %(prog)s --help-algo-desc    # Show available algorithms
        """
    )
    
    # Help options
    parser.add_argument("--help-all", action="store_true",
                       help="Show all available options")
    parser.add_argument("--help-algo-desc", action="store_true",
                       help="Show available algorithms with descriptions")
    parser.add_argument("--help-score-desc", action="store_true",
                       help="Show available scores with descriptions")
    parser.add_argument("--help-test-desc", action="store_true",
                       help="Show available tests with descriptions")
    parser.add_argument("--version", action="store_true",
                       help="Show version information")
    
    # Required options
    parser.add_argument("--dataset", required=False, action="append",
                       help="Input dataset file(s)")
    parser.add_argument("--algorithm", required=False,
                       help="Algorithm to use for causal discovery")
    
    # File options
    parser.add_argument("--out", dest="out_dir", default="./output",
                       help="Output directory (default: ./output)")
    parser.add_argument("--prefix", default="causal",
                       help="Output file prefix (default: causal)")
    parser.add_argument("--knowledge",
                       help="Prior knowledge file")
    parser.add_argument("--external-graph",
                       help="External graph file")
    parser.add_argument("--exclude-var",
                       help="File containing variables to exclude")
    parser.add_argument("--metadata",
                       help="Metadata file")
    
    # Data options
    parser.add_argument("--delimiter", default="tab",
                       choices=Delimiters.get_instance().get_names(),
                       help="Data delimiter (default: tab)")
    parser.add_argument("--data-type", default="continuous",
                       choices=DataTypes.get_instance().get_names(),
                       help="Data type (default: continuous)")
    parser.add_argument("--quote-char", default="",
                       help="Quote character")
    parser.add_argument("--missing-marker",
                       help="Missing value marker")
    parser.add_argument("--comment-marker",
                       help="Comment marker")
    parser.add_argument("--no-header", action="store_true",
                       help="Data file has no header")
    
    # Algorithm options
    parser.add_argument("--test",
                       help="Independence test to use")
    parser.add_argument("--score",
                       help="Score function to use")
    parser.add_argument("--thread", type=int, default=1,
                       help="Number of threads (default: 1)")
    
    # Graph manipulation options
    parser.add_argument("--json-graph", action="store_true",
                       help="Output graph in JSON format")
    parser.add_argument("--generate-complete-graph", action="store_true",
                       help="Generate complete graph")
    parser.add_argument("--extract-struct-model", action="store_true",
                       help="Extract structural model")
    
    # Other options
    parser.add_argument("--skip-validation", action="store_true",
                       help="Skip data validation")
    parser.add_argument("--experimental", action="store_true",
                       help="Show experimental algorithms and options")
    
    return parser


def parse(args: List[str]) -> CmdArgs:
    """
    Parse command-line arguments into CmdArgs object.
    
    Args:
        args: Command-line arguments
        
    Returns:
        CmdArgs: Parsed arguments
        
    Raises:
        CmdParserException: When parsing fails
    """
    try:
        parser = create_parser()
        parsed_args = parser.parse_args(args)
        
        # Create CmdArgs object
        cmd_args = CmdArgs()
        
        # File paths
        if parsed_args.dataset:
            cmd_args.dataset_files = [Path(f) for f in parsed_args.dataset]
        
        if parsed_args.knowledge:
            cmd_args.knowledge_file = Path(parsed_args.knowledge)
        
        if parsed_args.external_graph:
            cmd_args.external_graph_file = Path(parsed_args.external_graph)
        
        if parsed_args.exclude_var:
            cmd_args.exclude_variable_file = Path(parsed_args.exclude_var)
        
        if parsed_args.metadata:
            cmd_args.metadata_file = Path(parsed_args.metadata)
        
        cmd_args.out_directory = Path(parsed_args.out_dir)
        cmd_args.file_prefix = parsed_args.prefix
        
        # Data options
        cmd_args.delimiter = Delimiters.get_instance().get(parsed_args.delimiter)
        cmd_args.data_type = DataTypes.get_instance().get(parsed_args.data_type)
        cmd_args.quote_char = parsed_args.quote_char
        cmd_args.missing_value_marker = parsed_args.missing_marker
        cmd_args.comment_marker = parsed_args.comment_marker
        cmd_args.has_header = not parsed_args.no_header
        
        # Algorithm options
        if parsed_args.algorithm:
            algo_info = TetradAlgorithms.get_instance().get_algorithm(parsed_args.algorithm)
            if algo_info:
                cmd_args.algorithm_class = algo_info.algorithm_class
            else:
                raise CmdParserException(None, f"Unknown algorithm: {parsed_args.algorithm}")
        
        if parsed_args.test:
            test_info = TetradIndependenceTests.get_instance().get_test(parsed_args.test)
            if test_info:
                cmd_args.test_class = test_info.test_class
            else:
                raise CmdParserException(None, f"Unknown test: {parsed_args.test}")
        
        if parsed_args.score:
            score_info = TetradScores.get_instance().get_score(parsed_args.score)
            if score_info:
                cmd_args.score_class = score_info.score_class
            else:
                raise CmdParserException(None, f"Unknown score: {parsed_args.score}")
        
        cmd_args.num_of_threads = parsed_args.thread
        
        # Flags
        cmd_args.json_graph = parsed_args.json_graph
        cmd_args.generate_complete_graph = parsed_args.generate_complete_graph
        cmd_args.extract_struct_model = parsed_args.extract_struct_model
        cmd_args.skip_validation = parsed_args.skip_validation
        cmd_args.experimental = parsed_args.experimental
        
        return cmd_args
        
    except argparse.ArgumentError as e:
        raise CmdParserException(None, f"Argument parsing error: {e}")
    except Exception as e:
        raise CmdParserException(None, f"Parsing failed: {e}")