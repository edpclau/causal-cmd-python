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
Exception classes for causal-cmd-python.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

from typing import Optional, Any


class AlgorithmRunException(Exception):
    """
    Exception that occurs when an algorithm that is attempted to run or was running failed.
    """
    
    def __init__(self, message: Optional[str] = None, cause: Optional[Exception] = None):
        super().__init__(message)
        self.cause = cause


class ValidationException(Exception):
    """
    Exception that occurs when data validation fails.
    """
    
    def __init__(self, message: Optional[str] = None, cause: Optional[Exception] = None):
        super().__init__(message)
        self.cause = cause


class CmdParserException(Exception):
    """
    Exception that occurs when it fails to parse command-line options.
    """
    
    def __init__(self, parse_options: Any, message: Optional[str] = None, cause: Optional[Exception] = None):
        super().__init__(message)
        self.parse_options = parse_options
        self.cause = cause