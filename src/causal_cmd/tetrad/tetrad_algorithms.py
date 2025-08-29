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
The module tetrad_algorithms is a utility module for handling causal discovery algorithms.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

from typing import Dict, List, Optional, Type


class AlgorithmInfo:
    """Information about a causal discovery algorithm."""
    
    def __init__(self, name: str, description: str, algorithm_class: Type):
        self.name = name
        self.description = description
        self.algorithm_class = algorithm_class


class TetradAlgorithms:
    """Manages causal discovery algorithms."""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self._algorithms = self._init_algorithms()
            self._initialized = True
    
    def _init_algorithms(self) -> Dict[str, AlgorithmInfo]:
        """Initialize the available algorithms."""
        # Placeholder algorithms - in a real implementation, these would be
        # actual algorithm classes from causal discovery libraries
        algorithms = {
            "pc": AlgorithmInfo("PC", "PC algorithm for causal discovery", type),
            "ges": AlgorithmInfo("GES", "Greedy Equivalence Search", type),
            "fci": AlgorithmInfo("FCI", "Fast Causal Inference", type),
            "gfci": AlgorithmInfo("GFCI", "Greedy Fast Causal Inference", type),
            "rfci": AlgorithmInfo("RFCI", "Really Fast Causal Inference", type),
        }
        return algorithms
    
    @classmethod
    def get_instance(cls) -> 'TetradAlgorithms':
        """Get the singleton instance."""
        return cls()
    
    def get_algorithm_names(self) -> List[str]:
        """Get list of available algorithm names."""
        return list(self._algorithms.keys())
    
    def get_algorithm(self, name: str) -> Optional[AlgorithmInfo]:
        """Get algorithm info by name."""
        return self._algorithms.get(name.lower())
    
    def exists(self, name: str) -> bool:
        """Check if algorithm exists."""
        return name.lower() in self._algorithms
    
    def get_name(self, algorithm_class: Optional[Type]) -> str:
        """Get algorithm name by class."""
        if algorithm_class is None:
            return ""
        
        # Find algorithm by class
        for algo_info in self._algorithms.values():
            if algo_info.algorithm_class == algorithm_class:
                return algo_info.name
        
        return ""
    
    def takes_external_graph(self, algorithm_class: Optional[Type]) -> bool:
        """Check if algorithm accepts external graph."""
        # Placeholder implementation
        return False