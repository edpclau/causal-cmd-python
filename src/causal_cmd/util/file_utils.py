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
The module file_utils is a utility module for file management.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

from pathlib import Path
from typing import Union


def exists(file_path: Union[str, Path]) -> None:
    """
    Determine if a given file exists.
    
    Args:
        file_path: Path to the file to check
        
    Raises:
        FileNotFoundError: When file does not exist or when path is a directory
    """
    if isinstance(file_path, str):
        file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"File '{file_path}' does not exist.")
    
    if not file_path.is_file():
        raise FileNotFoundError(f"'{file_path}' is not a file.")