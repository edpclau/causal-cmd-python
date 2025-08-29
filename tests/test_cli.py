"""
Tests for causal-cmd-python command-line interface.
"""

import pytest
from pathlib import Path
import tempfile

from src.causal_cmd.cmd_parser import parse, create_parser
from src.causal_cmd.cmd_args import CmdArgs
from src.causal_cmd.exceptions import CmdParserException
from src.causal_cmd.main import main
from src.causal_cmd.args import clean, has_long_param, to_map_long_options


class TestCommandLineParsing:
    
    def test_basic_parsing(self):
        """Test basic command-line parsing."""
        with tempfile.NamedTemporaryFile(suffix='.csv') as tmp:
            args = [
                "--dataset", tmp.name,
                "--algorithm", "pc",
                "--out", "/tmp/test",
                "--delimiter", "comma"
            ]
            
            cmd_args = parse(args)
            
            assert isinstance(cmd_args, CmdArgs)
            assert len(cmd_args.dataset_files) == 1
            assert cmd_args.dataset_files[0] == Path(tmp.name)
            assert cmd_args.algorithm_class is not None
            assert cmd_args.out_directory == Path("/tmp/test")
            assert cmd_args.delimiter.get_name() == "comma"
    
    def test_parser_creation(self):
        """Test parser creation."""
        parser = create_parser()
        assert parser is not None
        
        # Test help generation doesn't crash
        help_text = parser.format_help()
        assert "Causal-cmd-python" in help_text
    
    def test_invalid_algorithm(self):
        """Test parsing with invalid algorithm."""
        with tempfile.NamedTemporaryFile(suffix='.csv') as tmp:
            args = [
                "--dataset", tmp.name,
                "--algorithm", "invalid_algorithm"
            ]
            
            with pytest.raises(CmdParserException):
                parse(args)
    
    def test_multiple_datasets(self):
        """Test parsing multiple dataset files."""
        with tempfile.NamedTemporaryFile(suffix='.csv') as tmp1, \
             tempfile.NamedTemporaryFile(suffix='.csv') as tmp2:
            
            args = [
                "--dataset", tmp1.name,
                "--dataset", tmp2.name,
                "--algorithm", "pc"
            ]
            
            cmd_args = parse(args)
            assert len(cmd_args.dataset_files) == 2
    
    def test_optional_parameters(self):
        """Test optional parameter parsing."""
        with tempfile.NamedTemporaryFile(suffix='.csv') as tmp:
            args = [
                "--dataset", tmp.name,
                "--algorithm", "pc",
                "--test", "fisher-z",
                "--score", "bic",
                "--thread", "4",
                "--json-graph",
                "--skip-validation"
            ]
            
            cmd_args = parse(args)
            assert cmd_args.test_class is not None
            assert cmd_args.score_class is not None
            assert cmd_args.num_of_threads == 4
            assert cmd_args.json_graph is True
            assert cmd_args.skip_validation is True


class TestArgsUtilities:
    
    def test_clean_args(self):
        """Test argument cleaning."""
        args = ["  --help  ", "", None, "--version"]
        cleaned = clean(args)
        assert cleaned == ["--help", "--version"]
    
    def test_has_long_param(self):
        """Test long parameter detection."""
        args = ["--help", "--dataset", "file.csv", "-v"]
        
        assert has_long_param(args, "help") is True
        assert has_long_param(args, "dataset") is True
        assert has_long_param(args, "version") is False
        assert has_long_param([], "help") is False
    
    def test_to_map_long_options(self):
        """Test mapping long options."""
        args = ["--dataset", "file.csv", "--algorithm", "pc", "--help"]
        option_map = to_map_long_options(args)
        
        assert option_map["dataset"] == "file.csv"
        assert option_map["algorithm"] == "pc"
        assert option_map["help"] is None


class TestMainApplication:
    
    def test_version_command(self, capsys):
        """Test version command."""
        try:
            main(["--version"])
        except SystemExit:
            pass
        
        captured = capsys.readouterr()
        assert "1.0.0" in captured.out
    
    def test_help_command(self, capsys):
        """Test help command."""
        try:
            main(["--help"])
        except SystemExit:
            pass
        
        captured = capsys.readouterr()
        assert "usage:" in captured.out
    
    def test_algorithm_descriptions(self, capsys):
        """Test algorithm descriptions command."""
        try:
            main(["--help-algo-desc"])
        except SystemExit:
            pass
        
        captured = capsys.readouterr()
        assert "Available Algorithms:" in captured.out
        assert "PC" in captured.out


if __name__ == "__main__":
    pytest.main([__file__])