# causal-cmd-python

## Introduction

Causal-cmd-python is a Python translation of the original Java-based causal-cmd tool. It provides a Command-Line Interface (CLI) for causal discovery algorithms, translating all functionality from Java to Python while maintaining compatibility with the original interface.

This Python version uses modern Python libraries like pandas, NetworkX, and argparse to provide the same causal discovery capabilities as the original Java implementation.

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or install the package in development mode:

```bash
pip install -e .
```

### Required Python Packages

- pandas >= 1.3.0
- networkx >= 2.6.0
- numpy >= 1.20.0
- click >= 8.0.0 (or argparse, built-in)

## Usage

### Basic Usage

```bash
python -m src.causal_cmd.main --dataset data.csv --algorithm pc --out results/
```

### Command Line Options

#### Help and Information
- `--help` - Show help message and exit
- `--help-all` - Show all available options
- `--help-algo-desc` - Show available algorithms with descriptions
- `--help-score-desc` - Show available scores with descriptions  
- `--help-test-desc` - Show available independence tests with descriptions
- `--version` - Show version information

#### Data Input
- `--dataset FILE` - Input dataset file(s) (can be specified multiple times)
- `--delimiter {tab,comma,semicolon,space,pipe}` - Data delimiter (default: tab)
- `--data-type {continuous,discrete,mixed,covariance}` - Data type (default: continuous)
- `--no-header` - Specify if data file has no header row
- `--quote-char CHAR` - Quote character for CSV parsing
- `--missing-marker STR` - Missing value marker
- `--comment-marker STR` - Comment line marker

#### Algorithm Configuration  
- `--algorithm NAME` - Algorithm to use (pc, ges, fci, gfci, rfci)
- `--test NAME` - Independence test (fisher-z, chi-square, g-square, kci)
- `--score NAME` - Score function (bic, aic, bdeu, sem-bic)
- `--thread N` - Number of threads to use (default: 1)

#### Output Options
- `--out DIR` - Output directory (default: ./output)
- `--prefix PREFIX` - Output file prefix (default: causal)
- `--json-graph` - Output graph in JSON format
- `--skip-validation` - Skip data validation

#### Graph Manipulation
- `--generate-complete-graph` - Generate complete graph
- `--extract-struct-model` - Extract structural model

### Examples

#### Basic PC Algorithm
```bash
python -m src.causal_cmd.main \
  --dataset mydata.csv \
  --algorithm pc \
  --delimiter comma \
  --out results/
```

#### GES with BIC Score
```bash
python -m src.causal_cmd.main \
  --dataset mydata.csv \
  --algorithm ges \
  --score bic \
  --delimiter comma \
  --json-graph \
  --out results/
```

#### Multiple Datasets
```bash
python -m src.causal_cmd.main \
  --dataset data1.csv \
  --dataset data2.csv \
  --algorithm pc \
  --test fisher-z \
  --out results/
```

## Available Algorithms

- **PC** - PC algorithm for causal discovery
- **GES** - Greedy Equivalence Search  
- **FCI** - Fast Causal Inference
- **GFCI** - Greedy Fast Causal Inference
- **RFCI** - Really Fast Causal Inference

## Available Independence Tests

- **Fisher-Z** - Fisher Z test for continuous data
- **Chi-Square** - Chi-square test for discrete data  
- **G-Square** - G-square test for discrete data
- **KCI** - Kernel Conditional Independence test

## Available Score Functions

- **BIC** - Bayesian Information Criterion
- **AIC** - Akaike Information Criterion
- **BDeu** - Bayesian Dirichlet equivalent uniform
- **SEM-BIC** - SEM Bayesian Information Criterion

## Output Files

The tool generates several output files:

- `{prefix}_out.txt` - Main output file with algorithm results and parameters
- `{prefix}_graph.json` - Graph in JSON format (when `--json-graph` is used)
- `{prefix}_graph.txt` - Graph in text format

## Translation from Java

This Python implementation is a complete translation of the original Java causal-cmd tool:

### Translated Components

1. **Core Application Logic**
   - `CausalCmdApplication.java` → `main.py`
   - `CmdParser.java` → `cmd_parser.py`  
   - `CmdArgs.java` → `cmd_args.py`

2. **Utility Classes**
   - `FileUtils.java` → `util/file_utils.py`
   - `GraphIO.java` → `util/graph_io.py`
   - `DateTime.java` → `util/datetime_util.py`
   - `WordUtil.java` → `util/word_util.py`

3. **Data Handling**  
   - `DataValidations.java` → `data/data_validations.py`
   - `DataFiles.java` → `data/data_files.py`

4. **Algorithm Integration**
   - `TetradRunner.java` → `tetrad/tetrad_runner.py`
   - `TetradAlgorithms.java` → `tetrad/tetrad_algorithms.py`
   - `TetradScores.java` → `tetrad/tetrad_scores.py`
   - `TetradIndependenceTests.java` → `tetrad/tetrad_independence_tests.py`

5. **Configuration and Parameters**
   - `CmdParams.java` → `cmd_params.py`
   - `DataTypes.java` → `data_types.py`
   - `Delimiters.java` → `delimiters.py`

### Key Differences from Java Version

- Uses pandas instead of Tetrad's data readers
- Uses NetworkX for graph representation instead of Tetrad graphs
- Uses Python's argparse instead of Apache Commons CLI
- Uses Python's pathlib instead of Java NIO Path
- Native Python exception handling instead of Java exceptions

## Development and Testing

### Running Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_utilities.py -v

# Run with coverage
python -m pytest tests/ --cov=src/causal_cmd
```

### Development Installation

```bash
# Install in development mode
pip install -e .

# Install development dependencies  
pip install -e .[dev]
```

## Architecture

The application follows the same modular architecture as the original Java version:

```
src/causal_cmd/
├── __init__.py           # Package initialization
├── main.py              # Main application entry point  
├── cmd_parser.py        # Command line argument parsing
├── cmd_args.py          # Command line arguments data class
├── exceptions.py        # Custom exception classes
├── args.py              # Argument processing utilities
├── cmd_params.py        # Parameter name constants
├── data_types.py        # Data type definitions
├── delimiters.py        # Delimiter definitions
├── data/                # Data handling modules
│   ├── data_files.py    # File loading and processing
│   └── data_validations.py # Data validation
├── tetrad/              # Algorithm integration
│   ├── tetrad_algorithms.py # Algorithm definitions
│   ├── tetrad_runner.py     # Algorithm execution
│   ├── tetrad_scores.py     # Score function definitions
│   └── tetrad_independence_tests.py # Independence test definitions
└── util/                # Utility modules
    ├── datetime_util.py # Date/time formatting
    ├── file_utils.py    # File operations
    ├── graph_io.py      # Graph I/O operations
    └── word_util.py     # String utilities
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality  
5. Run the test suite
6. Submit a pull request

## License

This project inherits the same license as the original Java causal-cmd tool:

GNU Lesser General Public License (LGPL) v2.1 or later

## Original Java Documentation

For more detailed algorithm documentation, refer to the original Java project:
- [Causal-cmd GitHub](https://github.com/bd2kccd/causal-cmd)
- [Center for Causal Discovery](http://www.ccd.pitt.edu/)

## Acknowledgments

This Python translation maintains the design and functionality of the original Java causal-cmd tool developed by the Center for Causal Discovery at the University of Pittsburgh.

Original Java implementation by Kevin V. Bui (kvb2@pitt.edu)
