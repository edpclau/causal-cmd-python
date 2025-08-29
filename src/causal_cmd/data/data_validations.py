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
The module data_validations is a utility module for validating data.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

import sys
from pathlib import Path
from typing import TextIO

from ..cmd_args import CmdArgs
from ..exceptions import ValidationException


def validate(cmd_args: CmdArgs, output: TextIO = sys.stdout) -> None:
    """
    Validate data files and command-line arguments.
    
    Args:
        cmd_args: Command-line arguments and configuration
        output: Output stream for validation messages
        
    Raises:
        ValidationException: When validation fails
    """
    output.write("Data Validation\n")
    output.write("=" * 80 + "\n")
    
    # Validate dataset files exist
    if not cmd_args.dataset_files:
        raise ValidationException("No dataset files specified")
    
    for dataset_file in cmd_args.dataset_files:
        if not dataset_file.exists():
            raise ValidationException(f"Dataset file does not exist: {dataset_file}")
        
        if not dataset_file.is_file():
            raise ValidationException(f"Dataset path is not a file: {dataset_file}")
        
        output.write(f"Dataset file: {dataset_file} - OK\n")
    
    # Validate optional files
    if cmd_args.knowledge_file:
        if not cmd_args.knowledge_file.exists():
            raise ValidationException(f"Knowledge file does not exist: {cmd_args.knowledge_file}")
        output.write(f"Knowledge file: {cmd_args.knowledge_file} - OK\n")
    
    if cmd_args.external_graph_file:
        if not cmd_args.external_graph_file.exists():
            raise ValidationException(f"External graph file does not exist: {cmd_args.external_graph_file}")
        output.write(f"External graph file: {cmd_args.external_graph_file} - OK\n")
    
    if cmd_args.metadata_file:
        if not cmd_args.metadata_file.exists():
            raise ValidationException(f"Metadata file does not exist: {cmd_args.metadata_file}")
        output.write(f"Metadata file: {cmd_args.metadata_file} - OK\n")
    
    # Validate output directory
    if cmd_args.out_directory:
        if not cmd_args.out_directory.exists():
            try:
                cmd_args.out_directory.mkdir(parents=True, exist_ok=True)
                output.write(f"Created output directory: {cmd_args.out_directory}\n")
            except Exception as e:
                raise ValidationException(f"Cannot create output directory {cmd_args.out_directory}: {e}")
        elif not cmd_args.out_directory.is_dir():
            raise ValidationException(f"Output path is not a directory: {cmd_args.out_directory}")
        else:
            output.write(f"Output directory: {cmd_args.out_directory} - OK\n")
    
    # Basic data type validation
    if cmd_args.data_type is None:
        output.write("Warning: No data type specified, assuming continuous\n")
    
    if cmd_args.delimiter is None:
        output.write("Warning: No delimiter specified, assuming tab\n")
    
    # Validate algorithm selection
    if cmd_args.algorithm_class is None:
        raise ValidationException("No algorithm specified")
    
    output.write("Data validation completed successfully\n")