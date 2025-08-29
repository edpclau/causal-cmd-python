"""
Causal-cmd-python: A Python command-line tool for causal discovery algorithms.

This package provides a Python implementation of the causal discovery algorithms
originally implemented in the Java-based causal-cmd tool.
"""

__version__ = "1.0.0"
__author__ = "Kevin V. Bui"
__email__ = "kvb2@pitt.edu"

from .main import main

__all__ = ["main"]