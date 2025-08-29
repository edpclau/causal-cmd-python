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
The module args is a utility module for parsing, extracting, and manipulating command-line arguments.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

from typing import List, Dict, Optional


def remove_long_option(args: List[str], option: str) -> List[str]:
    """
    Remove the given option from the command-line arguments.
    
    Args:
        args: Command-line arguments
        option: Option to remove
        
    Returns:
        List[str]: Filtered command-line arguments
    """
    args_to_keep = []
    skip = False
    
    for i, arg in enumerate(args):
        if arg.startswith("--"):
            value = arg[2:]
            if value == option:
                # Check if next argument is a value for this option
                if i + 1 < len(args) and not args[i + 1].startswith("-"):
                    skip = True
            else:
                args_to_keep.append(arg)
        else:
            if skip:
                skip = False
            else:
                args_to_keep.append(arg)
    
    return args_to_keep


def to_map_long_options(args: List[str]) -> Dict[str, Optional[str]]:
    """
    Extract multi-character name options into a parameter-argument collection.
    
    Args:
        args: Command-line arguments
        
    Returns:
        Dict[str, Optional[str]]: Parameter-argument collection
    """
    option_map = {}
    key = None
    
    for arg in args:
        if key is not None:
            if arg.startswith("--"):
                option_map[key] = None
            else:
                option_map[key] = arg
            key = None
        
        if arg.startswith("--"):
            key = arg[2:]
    
    if key is not None:
        option_map[key] = None
    
    return option_map


def to_map_options(args: List[str]) -> Dict[str, Optional[str]]:
    """
    Extract multi-character and single-character name options into a parameter-argument collection.
    
    Args:
        args: Command-line arguments
        
    Returns:
        Dict[str, Optional[str]]: Parameter-argument collection
    """
    option_map = {}
    key = None
    
    for arg in args:
        if key is not None:
            if arg.startswith("--") or arg.startswith("-"):
                option_map[key] = None
            else:
                option_map[key] = arg
            key = None
        
        if arg.startswith("--"):
            key = arg[2:]
        elif arg.startswith("-"):
            key = arg[1:]
    
    if key is not None:
        option_map[key] = None
    
    return option_map


def has_long_param(args: List[str], option: str) -> bool:
    """
    Check if the given option is in the command-line arguments.
    
    Args:
        args: Command-line arguments
        option: Option to check for
        
    Returns:
        bool: True if the given option is found in the command-line arguments
    """
    if not args:
        return False
    
    for arg in args:
        if arg.startswith("--"):
            value = arg[2:]
            if value == option:
                return True
    
    return False


def is_empty(args: Optional[List[str]]) -> bool:
    """
    Test if the command-line arguments has any parameters or arguments.
    
    Args:
        args: Command-line arguments
        
    Returns:
        bool: True if the command-line arguments has no parameters or arguments
    """
    return args is None or len(args) == 0


def clean(args: Optional[List[str]]) -> List[str]:
    """
    Remove extra spaces in the parameter names and arguments.
    
    Args:
        args: Command-line arguments
        
    Returns:
        List[str]: Cleaned command-line arguments
    """
    if args is None:
        return []
    
    return [arg.strip() for arg in args if arg and arg.strip()]