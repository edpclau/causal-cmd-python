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
The module cmd_args holds values extracted from the command-line arguments.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

from pathlib import Path
from typing import List, Optional, Dict, Any, Type
from dataclasses import dataclass, field

from .data_types import DataType
from .delimiters import Delimiter


@dataclass
class CmdArgs:
    """Holds values extracted from the command-line arguments."""
    
    # File paths
    dataset_files: List[Path] = field(default_factory=list)
    knowledge_file: Optional[Path] = None
    external_graph_file: Optional[Path] = None
    exclude_variable_file: Optional[Path] = None
    metadata_file: Optional[Path] = None
    out_directory: Optional[Path] = None
    
    # File options
    file_prefix: str = "causal"
    quote_char: str = ""
    missing_value_marker: Optional[str] = None
    comment_marker: Optional[str] = None
    has_header: bool = True
    
    # Algorithm and data options
    data_type: Optional[DataType] = None
    delimiter: Optional[Delimiter] = None
    algorithm_class: Optional[Type] = None
    score_class: Optional[Type] = None
    test_class: Optional[Type] = None
    num_categories: int = 2
    
    # Processing options
    skip_validation: bool = False
    json_graph: bool = False
    num_of_threads: int = 1
    has_ensemble_option: bool = False
    
    # Graph manipulation options
    choose_dag_in_pattern: bool = False
    choose_mag_in_pag: bool = False
    generate_pattern_from_dag: bool = False
    generate_pag_from_dag: bool = False
    generate_pag_from_ts_dag: bool = False
    make_bidirected_undirected: bool = False
    make_undirected_bidirected: bool = False
    make_all_edges_undirected: bool = False
    generate_complete_graph: bool = False
    extract_struct_model: bool = False
    
    # Other flags
    experimental: bool = False
    default_param_values: bool = False
    
    # Algorithm parameters
    parameters: Dict[str, str] = field(default_factory=dict)
    
    # Convenience methods
    def is_skip_validation(self) -> bool:
        """Check if data validation should be skipped."""
        return self.skip_validation
    
    def is_json_graph(self) -> bool:
        """Check if graph output should be in JSON format."""
        return self.json_graph
    
    def is_generate_complete_graph(self) -> bool:
        """Check if complete graph should be generated."""
        return self.generate_complete_graph
    
    def is_extract_struct_model(self) -> bool:
        """Check if structural model should be extracted."""
        return self.extract_struct_model
    
    def get_algorithm_class(self) -> Optional[Type]:
        """Get the algorithm class."""
        return self.algorithm_class
    
    def get_test_class(self) -> Optional[Type]:
        """Get the independence test class."""
        return self.test_class
    
    def get_score_class(self) -> Optional[Type]:
        """Get the score class."""
        return self.score_class