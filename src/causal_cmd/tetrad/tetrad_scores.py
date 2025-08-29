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
The module tetrad_scores handles scoring functions for causal discovery.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

from typing import Dict, List, Optional, Type


class ScoreInfo:
    """Information about a scoring function."""
    
    def __init__(self, name: str, description: str, score_class: Type):
        self.name = name
        self.description = description
        self.score_class = score_class


class TetradScores:
    """Manages scoring functions for causal discovery."""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self._scores = self._init_scores()
            self._initialized = True
    
    def _init_scores(self) -> Dict[str, ScoreInfo]:
        """Initialize the available scores."""
        scores = {
            "bic": ScoreInfo("BIC", "Bayesian Information Criterion", type),
            "aic": ScoreInfo("AIC", "Akaike Information Criterion", type),
            "bdeu": ScoreInfo("BDeu", "Bayesian Dirichlet equivalent uniform", type),
            "sem-bic": ScoreInfo("SEM-BIC", "SEM Bayesian Information Criterion", type),
        }
        return scores
    
    @classmethod
    def get_instance(cls) -> 'TetradScores':
        """Get the singleton instance."""
        return cls()
    
    def get_score_names(self) -> List[str]:
        """Get list of available score names."""
        return list(self._scores.keys())
    
    def get_score(self, name: str) -> Optional[ScoreInfo]:
        """Get score info by name."""
        return self._scores.get(name.lower())
    
    def exists(self, name: str) -> bool:
        """Check if score exists."""
        return name.lower() in self._scores
    
    def get_name(self, score_class: Optional[Type]) -> str:
        """Get score name by class."""
        if score_class is None:
            return ""
        
        for score_info in self._scores.values():
            if score_info.score_class == score_class:
                return score_info.name
        
        return ""