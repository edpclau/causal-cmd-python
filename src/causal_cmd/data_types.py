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
The module data_types contains the data types supported by causal discovery algorithms.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

from enum import Enum
from typing import List, Optional


class DataType(Enum):
    """Data types supported by causal discovery algorithms."""
    
    CONTINUOUS = "continuous"
    DISCRETE = "discrete"
    MIXED = "mixed"
    COVARIANCE = "covariance"


class DataTypes:
    """Manages data types supported by causal discovery algorithms."""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self._data_types = {dt.value.lower(): dt for dt in DataType}
            self._initialized = True
    
    @classmethod
    def get_instance(cls) -> 'DataTypes':
        """Get the singleton instance."""
        return cls()
    
    def get_names(self) -> List[str]:
        """Get list of available data type names."""
        return list(self._data_types.keys())
    
    def get(self, data_type_name: Optional[str]) -> Optional[DataType]:
        """Get DataType enum by name."""
        if data_type_name is None:
            return None
        return self._data_types.get(data_type_name.lower())
    
    def exists(self, data_type_name: Optional[str]) -> bool:
        """Check if data type name exists."""
        if data_type_name is None:
            return False
        return data_type_name.lower() in self._data_types