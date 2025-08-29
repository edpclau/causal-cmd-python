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
The module datetime_util is used to format date-time to string.

Author: Kevin V. Bui (kvb2@pitt.edu)
"""

from datetime import datetime
from typing import Optional


def print_now() -> str:
    """
    Print the current date-time.
    
    Returns:
        str: The current date-time formatted as string
    """
    return print_date(datetime.now())


def print_date(date: Optional[datetime] = None) -> str:
    """
    Format a date-time object to string.
    
    Args:
        date: Date-time object to format. If None, uses current time.
        
    Returns:
        str: A formatted date-time string
    """
    if date is None:
        date = datetime.now()
    
    # Format: "EEE, MMMM dd, yyyy hh:mm:ss a"
    # Example: "Wed, January 15, 2019 02:58:45 PM"
    return date.strftime("%a, %B %d, %Y %I:%M:%S %p")