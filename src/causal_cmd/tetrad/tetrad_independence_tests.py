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
The module tetrad_independence_tests handles independence tests for causal discovery.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

from typing import Dict, List, Optional, Type


class TestInfo:
    """Information about an independence test."""
    
    def __init__(self, name: str, description: str, test_class: Type):
        self.name = name
        self.description = description
        self.test_class = test_class


class TetradIndependenceTests:
    """Manages independence tests for causal discovery."""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self._tests = self._init_tests()
            self._initialized = True
    
    def _init_tests(self) -> Dict[str, TestInfo]:
        """Initialize the available independence tests."""
        tests = {
            "fisher-z": TestInfo("Fisher-Z", "Fisher Z independence test for continuous data", type),
            "chi-square": TestInfo("Chi-Square", "Chi-square independence test for discrete data", type),
            "g-square": TestInfo("G-Square", "G-square independence test for discrete data", type),
            "kci": TestInfo("KCI", "Kernel Conditional Independence test", type),
        }
        return tests
    
    @classmethod
    def get_instance(cls) -> 'TetradIndependenceTests':
        """Get the singleton instance."""
        return cls()
    
    def get_test_names(self) -> List[str]:
        """Get list of available test names."""
        return list(self._tests.keys())
    
    def get_test(self, name: str) -> Optional[TestInfo]:
        """Get test info by name."""
        return self._tests.get(name.lower())
    
    def exists(self, name: str) -> bool:
        """Check if test exists."""
        return name.lower() in self._tests
    
    def get_name(self, test_class: Optional[Type]) -> str:
        """Get test name by class."""
        if test_class is None:
            return ""
        
        for test_info in self._tests.values():
            if test_info.test_class == test_class:
                return test_info.name
        
        return ""