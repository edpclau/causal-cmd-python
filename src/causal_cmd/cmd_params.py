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
The module cmd_params contains all the command-line parameter names.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""


class CmdParams:
    """Contains all the command-line parameter names."""
    
    # user guide
    HELP = "help"
    HELP_ALL = "help-all"
    HELP_ALGO_DESC = "help-algo-desc"
    HELP_SCORE_DESC = "help-score-desc"
    HELP_TEST_DESC = "help-test-desc"
    VERSION = "version"

    SKIP_VALIDATION = "skip-validation"

    # output
    FILE_PREFIX = "prefix"
    JSON_GRAPH = "json-graph"
    DIR_OUT = "out"

    # file
    DATASET = "dataset"
    KNOWLEDGE = "knowledge"
    EXTERNAL_GRAPH = "external-graph"
    EXCLUDE_VARIABLE = "exclude-var"
    METADATA = "metadata"

    # options for dataset files
    DELIMITER = "delimiter"
    QUOTE_CHAR = "quote-char"
    MISSING_MARKER = "missing-marker"
    COMMENT_MARKER = "comment-marker"
    NO_HEADER = "no-header"

    ALGORITHM = "algorithm"
    DATA_TYPE = "data-type"
    TEST = "test"
    SCORE = "score"

    NUM_CATEGORIES = "numCategories"
    TARGET_NAME = "targetName"

    THREAD = "thread"

    # graph manipulations
    CHOOSE_DAG_IN_PATTERN = "choose-dag-in-pattern"
    CHOOSE_MAG_IN_PAG = "choose-mag-in-pag"
    GENERATE_PATTERN_FROM_DAG = "genereate-pattern-from-dag"
    GENERATE_PAG_FROM_DAG = "genereate-pag-from-dag"
    GENERATE_PAG_FROM_TSDAG = "genereate-pag-from-tsdag"
    MAKE_BIDIRECTED_UNDIRECTED = "make-bidirected-undirected"
    MAKE_UNDIRECTED_BIDIRECTED = "make-undirected-bidirected"
    MAKE_ALL_EDGES_UNDIRECTED = "make-all-edges-undirected"
    GENEREATE_COMPLETE_GRAPH = "generate-complete-graph"
    EXTRACT_STRUCT_MODEL = "extract-struct-model"

    EXPERIMENTAL = "experimental"

    DEFAULT = "default"