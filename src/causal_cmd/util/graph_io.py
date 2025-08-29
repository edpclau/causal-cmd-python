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
The module graph_io is a utility module for converting and writing out graph objects.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

import json
from pathlib import Path
from typing import Any, Union


def write_as_txt(graph: Any, path: Union[str, Path]) -> None:
    """
    Write out graph object to a text file.
    
    Args:
        graph: Graph object (will use str() representation)
        path: Path to write output text file
        
    Raises:
        IOError: When unable to create or write file
    """
    if isinstance(path, str):
        path = Path(path)
    
    try:
        graph_str = str(graph)
        lines = graph_str.split('\n')
        
        with path.open('w', encoding='utf-8') as f:
            for line in lines:
                f.write(line.strip() + '\n')
    except Exception as e:
        raise IOError(f"Unable to write graph to {path}: {e}")


def write_as_json(graph: Any, path: Union[str, Path]) -> None:
    """
    Write out graph object to a JSON file.
    
    Args:
        graph: Graph object (will be JSON serialized)
        path: Path to write output JSON file
        
    Raises:
        IOError: When unable to create or write file
    """
    if isinstance(path, str):
        path = Path(path)
    
    try:
        # For networkx graphs, convert to JSON-serializable format
        if hasattr(graph, 'nodes') and hasattr(graph, 'edges'):
            # NetworkX graph
            graph_data = {
                'nodes': list(graph.nodes(data=True)),
                'edges': list(graph.edges(data=True)),
                'graph': dict(graph.graph) if hasattr(graph, 'graph') else {}
            }
        else:
            # Try to serialize the object directly
            try:
                # If the object has a to_dict method, use it
                if hasattr(graph, 'to_dict'):
                    graph_data = graph.to_dict()
                else:
                    # Otherwise, try to serialize as-is
                    graph_data = graph
            except (TypeError, AttributeError):
                # If serialization fails, convert to string representation
                graph_data = {'string_representation': str(graph)}
        
        with path.open('w', encoding='utf-8') as f:
            json.dump(graph_data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        raise IOError(f"Unable to write graph JSON to {path}: {e}")