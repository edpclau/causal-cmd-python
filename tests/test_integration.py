"""
Integration tests for causal-cmd-python end-to-end workflow.
"""

import pytest
from pathlib import Path
import tempfile
import json
import pandas as pd

from src.causal_cmd.main import main


class TestEndToEndWorkflow:
    
    @pytest.fixture
    def sample_data_file(self):
        """Create a sample CSV data file for testing."""
        data = {
            'X1': [1.0, 2.0, 3.0, 4.0, 5.0],
            'X2': [2.1, 3.2, 4.3, 5.4, 6.5],
            'X3': [3.2, 4.3, 5.4, 6.5, 7.6],
            'X4': [4.3, 5.4, 6.5, 7.6, 8.7],
            'X5': [5.4, 6.5, 7.6, 8.7, 9.8]
        }
        df = pd.DataFrame(data)
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            df.to_csv(f, index=False)
            return Path(f.name)
    
    def test_complete_workflow(self, sample_data_file):
        """Test complete workflow from data loading to output generation."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_dir = Path(tmpdir)
            
            # Run the main application
            args = [
                "--dataset", str(sample_data_file),
                "--algorithm", "pc",
                "--out", str(output_dir),
                "--delimiter", "comma",
                "--json-graph",
                "--prefix", "test"
            ]
            
            # Should complete without errors
            main(args)
            
            # Check outputs
            txt_output = output_dir / "test_out.txt"
            json_output = output_dir / "test_graph.json"
            
            assert txt_output.exists(), "Text output file should be created"
            assert json_output.exists(), "JSON graph file should be created"
            
            # Verify text output content
            content = txt_output.read_text()
            assert "PC" in content, "Algorithm name should be in output"
            assert "Data Validation" in content, "Validation section should be present"
            assert "Algorithm Execution" in content, "Execution section should be present"
            assert "Loaded 1 file(s)" in content, "Should report loading 1 file"
            assert "Total rows: 5" in content, "Should report correct row count"
            assert "Total columns: 5" in content, "Should report correct column count"
            
            # Verify JSON output content
            with json_output.open() as f:
                graph_data = json.load(f)
                assert "nodes" in graph_data, "JSON should contain nodes"
                assert "edges" in graph_data, "JSON should contain edges"
                assert len(graph_data["nodes"]) == 5, "Should have 5 nodes"
    
    def test_workflow_with_validation_skip(self, sample_data_file):
        """Test workflow with validation skipped."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_dir = Path(tmpdir)
            
            args = [
                "--dataset", str(sample_data_file),
                "--algorithm", "ges",
                "--out", str(output_dir),
                "--delimiter", "comma",
                "--skip-validation"
            ]
            
            main(args)
            
            txt_output = output_dir / "causal_out.txt"
            assert txt_output.exists()
            
            content = txt_output.read_text()
            assert "Data Validation" not in content, "Validation should be skipped"
            assert "algorithm:" in content.lower(), "Algorithm should be specified in output"
    
    def test_workflow_with_score_and_test(self, sample_data_file):
        """Test workflow with score and independence test specified."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_dir = Path(tmpdir)
            
            args = [
                "--dataset", str(sample_data_file),
                "--algorithm", "pc",
                "--test", "fisher-z",
                "--score", "bic",
                "--out", str(output_dir),
                "--delimiter", "comma",
                "--thread", "2"
            ]
            
            main(args)
            
            txt_output = output_dir / "causal_out.txt"
            assert txt_output.exists()
            
            content = txt_output.read_text()
            assert "test of independence: Fisher-Z" in content
            assert "score: BIC" in content
            assert "number of threads: 2" in content
    
    def test_workflow_with_missing_dataset(self):
        """Test workflow with missing dataset file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_dir = Path(tmpdir)
            
            args = [
                "--dataset", "/nonexistent/file.csv",
                "--algorithm", "pc",
                "--out", str(output_dir)
            ]
            
            # Should fail with validation error
            with pytest.raises(SystemExit):
                main(args)
    
    def test_multiple_datasets_workflow(self, sample_data_file):
        """Test workflow with multiple dataset files."""
        # Create a second dataset file
        data2 = {
            'Y1': [1.5, 2.5, 3.5, 4.5, 5.5],
            'Y2': [2.6, 3.7, 4.8, 5.9, 7.0]
        }
        df2 = pd.DataFrame(data2)
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            df2.to_csv(f, index=False)
            sample_data_file2 = Path(f.name)
        
        try:
            with tempfile.TemporaryDirectory() as tmpdir:
                output_dir = Path(tmpdir)
                
                args = [
                    "--dataset", str(sample_data_file),
                    "--dataset", str(sample_data_file2),
                    "--algorithm", "pc",
                    "--out", str(output_dir),
                    "--delimiter", "comma"
                ]
                
                main(args)
                
                txt_output = output_dir / "causal_out.txt"
                assert txt_output.exists()
                
                content = txt_output.read_text()
                assert "Loaded 2 file(s)" in content
                assert "Total rows: 10" in content  # 5 + 5
                assert "Total columns: 7" in content  # 5 + 2
        finally:
            sample_data_file2.unlink()
    
    def test_complete_graph_generation(self, sample_data_file):
        """Test complete graph generation option."""
        with tempfile.TemporaryDirectory() as tmpdir:
            output_dir = Path(tmpdir)
            
            args = [
                "--dataset", str(sample_data_file),
                "--algorithm", "pc",
                "--out", str(output_dir),
                "--delimiter", "comma",
                "--generate-complete-graph",
                "--json-graph"
            ]
            
            main(args)
            
            json_output = output_dir / "causal_graph.json"
            assert json_output.exists()
            
            with json_output.open() as f:
                graph_data = json.load(f)
                # Complete graph with 5 nodes should have more edges
                assert len(graph_data["edges"]) >= 3


if __name__ == "__main__":
    pytest.main([__file__])