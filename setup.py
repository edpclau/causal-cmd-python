#!/usr/bin/env python3
"""
Setup script for causal-cmd-python
"""

from setuptools import setup, find_packages
import pathlib

# Get the long description from the README file
here = pathlib.Path(__file__).parent.resolve()
long_description = (here / "README.md").read_text(encoding="utf-8")

setup(
    name="causal-cmd-python",
    version="1.0.0",
    description="A Python command-line tool for causal discovery algorithms",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/edpclau/causal-cmd-python",
    author="Kevin V. Bui",
    author_email="kvb2@pitt.edu",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: GNU Lesser General Public License v2 or later (LGPLv2+)",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    keywords="causal discovery, machine learning, statistics",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.20.0",
        "pandas>=1.3.0",
        "scipy>=1.7.0",
        "scikit-learn>=1.0.0",
        "networkx>=2.6.0",
        "click>=8.0.0",
        "pathlib2>=2.3.0; python_version<'3.4'",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=21.0",
            "flake8>=3.8",
            "mypy>=0.9",
        ],
        "causal": [
            "causal-learn>=0.1.0",
            "pgmpy>=0.1.16",
        ],
    },
    entry_points={
        "console_scripts": [
            "causal-cmd=causal_cmd.main:main",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/edpclau/causal-cmd-python/issues",
        "Source": "https://github.com/edpclau/causal-cmd-python/",
    },
)