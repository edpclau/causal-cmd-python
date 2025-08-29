"""
Tests for causal-cmd-python utility functions.
"""

import pytest
from pathlib import Path
import tempfile
import json

from src.causal_cmd.util.datetime_util import print_now, print_date
from src.causal_cmd.util.word_util import to_yes_or_no
from src.causal_cmd.util.file_utils import exists
from src.causal_cmd.util.graph_io import write_as_txt, write_as_json
from src.causal_cmd.exceptions import ValidationException, AlgorithmRunException, CmdParserException
from src.causal_cmd.cmd_params import CmdParams
from src.causal_cmd.data_types import DataTypes, DataType
from src.causal_cmd.delimiters import Delimiters, Delimiter


class TestUtilityFunctions:
    
    def test_datetime_print_now(self):
        """Test that print_now returns a formatted string."""
        result = print_now()
        assert isinstance(result, str)
        assert len(result) > 10  # Should be a formatted date string
    
    def test_word_util_to_yes_or_no(self):
        """Test word utility conversion."""
        assert to_yes_or_no("true") == "yes"
        assert to_yes_or_no("false") == "no"
        assert to_yes_or_no("other") == "other"
    
    def test_file_utils_exists(self):
        """Test file existence validation."""
        # Test with non-existent file
        with pytest.raises(FileNotFoundError):
            exists(Path("/non/existent/file"))
        
        # Test with existing file
        with tempfile.NamedTemporaryFile() as tmp:
            exists(Path(tmp.name))  # Should not raise
    
    def test_graph_io_write_functions(self):
        """Test graph I/O functions."""
        import networkx as nx
        
        # Create a simple graph
        graph = nx.DiGraph()
        graph.add_edges_from([("A", "B"), ("B", "C")])
        
        with tempfile.TemporaryDirectory() as tmpdir:
            # Test text output
            txt_file = Path(tmpdir) / "test.txt"
            write_as_txt(graph, txt_file)
            assert txt_file.exists()
            
            # Test JSON output
            json_file = Path(tmpdir) / "test.json"
            write_as_json(graph, json_file)
            assert json_file.exists()
            
            # Verify JSON content
            with json_file.open() as f:
                data = json.load(f)
                assert "nodes" in data
                assert "edges" in data


class TestDataTypes:
    
    def test_data_types_singleton(self):
        """Test DataTypes singleton pattern."""
        dt1 = DataTypes.get_instance()
        dt2 = DataTypes.get_instance()
        assert dt1 is dt2
    
    def test_data_types_functionality(self):
        """Test DataTypes functionality."""
        dt = DataTypes.get_instance()
        
        # Test get_names
        names = dt.get_names()
        assert isinstance(names, list)
        assert "continuous" in names
        
        # Test get
        continuous = dt.get("continuous")
        assert continuous == DataType.CONTINUOUS
        
        # Test exists
        assert dt.exists("continuous")
        assert not dt.exists("invalid_type")


class TestDelimiters:
    
    def test_delimiters_singleton(self):
        """Test Delimiters singleton pattern."""
        d1 = Delimiters.get_instance()
        d2 = Delimiters.get_instance()
        assert d1 is d2
    
    def test_delimiters_functionality(self):
        """Test Delimiters functionality."""
        d = Delimiters.get_instance()
        
        # Test get_names
        names = d.get_names()
        assert isinstance(names, list)
        assert "tab" in names
        
        # Test get
        tab = d.get("tab")
        assert tab == Delimiter.TAB
        assert tab.get_value() == "\t"
        
        # Test exists
        assert d.exists("comma")
        assert not d.exists("invalid_delimiter")


class TestExceptions:
    
    def test_algorithm_run_exception(self):
        """Test AlgorithmRunException."""
        exc = AlgorithmRunException("test message")
        assert str(exc) == "test message"
    
    def test_validation_exception(self):
        """Test ValidationException."""
        exc = ValidationException("validation failed")
        assert str(exc) == "validation failed"
    
    def test_cmd_parser_exception(self):
        """Test CmdParserException."""
        exc = CmdParserException(None, "parsing failed")
        assert str(exc) == "parsing failed"
        assert exc.parse_options is None


class TestCmdParams:
    
    def test_cmd_params_constants(self):
        """Test CmdParams constants are defined."""
        assert hasattr(CmdParams, 'HELP')
        assert hasattr(CmdParams, 'VERSION')
        assert hasattr(CmdParams, 'DATASET')
        assert hasattr(CmdParams, 'ALGORITHM')
        assert CmdParams.HELP == "help"
        assert CmdParams.VERSION == "version"


if __name__ == "__main__":
    pytest.main([__file__])