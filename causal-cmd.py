#!/usr/bin/env python3
"""
Convenience script to run causal-cmd-python.
"""

import sys
from pathlib import Path

# Add the src directory to Python path
src_dir = Path(__file__).parent / "src"
sys.path.insert(0, str(src_dir))

from causal_cmd.main import main

if __name__ == "__main__":
    main()