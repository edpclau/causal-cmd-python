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
The module data_files handles data file operations and loading.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

import pandas as pd
from pathlib import Path
from typing import List, Optional, Any

from ..cmd_args import CmdArgs
from ..data_types import DataType
from ..delimiters import Delimiter
from ..exceptions import AlgorithmRunException


def load_data(cmd_args: CmdArgs) -> List[pd.DataFrame]:
    """
    Load data files based on command-line arguments.
    
    Args:
        cmd_args: Command-line arguments and configuration
        
    Returns:
        List[pd.DataFrame]: List of loaded dataframes
        
    Raises:
        AlgorithmRunException: When data loading fails
    """
    dataframes = []
    
    for dataset_file in cmd_args.dataset_files:
        try:
            # Determine delimiter
            delimiter = ","  # default
            if cmd_args.delimiter:
                delimiter = cmd_args.delimiter.get_value()
            
            # Determine quote character
            quotechar = None
            if cmd_args.quote_char and cmd_args.quote_char.strip():
                quotechar = cmd_args.quote_char.strip()[0]
            
            # Load the dataframe
            read_csv_args = {
                'delimiter': delimiter,
                'header': 0 if cmd_args.has_header else None,
                'skipinitialspace': True
            }
            
            # Only add quotechar if it's specified
            if quotechar:
                read_csv_args['quotechar'] = quotechar
            
            # Add na_values if specified
            if cmd_args.missing_value_marker:
                read_csv_args['na_values'] = [cmd_args.missing_value_marker]
            
            # Add comment if specified
            if cmd_args.comment_marker:
                read_csv_args['comment'] = cmd_args.comment_marker
            
            df = pd.read_csv(dataset_file, **read_csv_args)
            
            # Basic data preprocessing
            if not cmd_args.has_header:
                # Generate column names if no header
                df.columns = [f"X{i+1}" for i in range(len(df.columns))]
            
            dataframes.append(df)
            
        except Exception as e:
            raise AlgorithmRunException(f"Failed to load dataset file {dataset_file}: {e}")
    
    return dataframes


def get_data_info(dataframes: List[pd.DataFrame]) -> dict:
    """
    Get information about the loaded data.
    
    Args:
        dataframes: List of loaded dataframes
        
    Returns:
        dict: Dictionary containing data information
    """
    if not dataframes:
        return {"total_files": 0, "total_rows": 0, "total_columns": 0}
    
    total_rows = sum(len(df) for df in dataframes)
    total_columns = sum(len(df.columns) for df in dataframes)
    
    return {
        "total_files": len(dataframes),
        "total_rows": total_rows,
        "total_columns": total_columns,
        "file_shapes": [df.shape for df in dataframes],
        "column_names": [list(df.columns) for df in dataframes]
    }