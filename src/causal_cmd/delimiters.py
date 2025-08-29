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
The module delimiters contains the data delimiters supported by the data reader.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

from enum import Enum
from typing import List, Optional


class Delimiter(Enum):
    """Data delimiters supported by the data reader."""
    
    TAB = ("tab", "\t")
    COMMA = ("comma", ",")
    SEMICOLON = ("semicolon", ";")
    SPACE = ("space", " ")
    PIPE = ("pipe", "|")
    
    def __init__(self, name: str, value: str):
        self.delimiter_name = name
        self.delimiter_value = value
    
    def get_name(self) -> str:
        """Get the delimiter name."""
        return self.delimiter_name
    
    def get_value(self) -> str:
        """Get the delimiter character."""
        return self.delimiter_value


class Delimiters:
    """Manages data delimiters supported by the data reader."""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self._delimiters = {d.get_name().lower(): d for d in Delimiter}
            self._initialized = True
    
    @classmethod
    def get_instance(cls) -> 'Delimiters':
        """Get the singleton instance."""
        return cls()
    
    def get_names(self) -> List[str]:
        """Get list of available delimiter names."""
        return list(self._delimiters.keys())
    
    def get(self, delimiter_name: Optional[str]) -> Optional[Delimiter]:
        """Get Delimiter enum by name."""
        if delimiter_name is None:
            return None
        return self._delimiters.get(delimiter_name.lower())
    
    def exists(self, delimiter_name: Optional[str]) -> bool:
        """Check if delimiter name exists."""
        if delimiter_name is None:
            return False
        return delimiter_name.lower() in self._delimiters