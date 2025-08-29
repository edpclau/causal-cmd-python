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
The module word_util is a utility module for converting string values.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""


def to_yes_or_no(value: str) -> str:
    """
    Convert true/false value to yes/no.
    
    Args:
        value: true or false literal value
        
    Returns:
        str: "yes" if the value is "true", "no" if "false", otherwise returns the original value
    """
    if value == "true":
        return "yes"
    elif value == "false":
        return "no"
    else:
        return value