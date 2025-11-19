"""
Fiscal year utilities for Bikram Sambat dates.

This module provides utilities for working with fiscal years in the Bikram Sambat calendar.
The fiscal year typically starts on Shrawan 1 (month 4, day 1) and ends on Ashad 32/31.
"""

import datetime
import bikram_sambat
from typing import Union, Tuple, Optional
from .config import get_fiscal_year_start_month, get_fiscal_year_start_day


def get_fiscal_year(
    date: Union[bikram_sambat.date, datetime.date, bikram_sambat.datetime, datetime.datetime, None] = None
) -> int:
    """
    Get the fiscal year for a given date.
    
    Args:
        date: BS or AD date/datetime. If None, uses current date.
    
    Returns:
        int: The fiscal year (BS year when the fiscal year starts).
    
    Example:
        >>> # For date 2080-02-15 (before Shrawan 1, 2080)
        >>> get_fiscal_year(bikram_sambat.date(2080, 2, 15))
        2079  # Fiscal year 2079/80
        
        >>> # For date 2080-05-15 (after Shrawan 1, 2080)
        >>> get_fiscal_year(bikram_sambat.date(2080, 5, 15))
        2080  # Fiscal year 2080/81
    """
    if date is None:
        bs_date = bikram_sambat.date.today()
    elif isinstance(date, (datetime.date, datetime.datetime)) and not isinstance(date, (bikram_sambat.date, bikram_sambat.datetime)):
        # Convert AD to BS
        if isinstance(date, datetime.datetime):
            bs_date = bikram_sambat.datetime.fromgregorian(date).date()
        else:
            bs_date = bikram_sambat.date.fromgregorian(date)
    elif isinstance(date, bikram_sambat.datetime):
        bs_date = date.date()
    else:
        bs_date = date
    
    fy_start_month = get_fiscal_year_start_month()
    fy_start_day = get_fiscal_year_start_day()
    
    # If the date is before the fiscal year start, it belongs to the previous fiscal year
    if (bs_date.month < fy_start_month) or (bs_date.month == fy_start_month and bs_date.day < fy_start_day):
        return bs_date.year - 1
    else:
        return bs_date.year


def get_fiscal_year_start(
    fiscal_year: Optional[int] = None,
    as_ad: bool = False
) -> Union[bikram_sambat.date, datetime.date]:
    """
    Get the start date of a fiscal year.
    
    Args:
        fiscal_year: The fiscal year (BS year). If None, uses current fiscal year.
        as_ad: If True, returns the date in AD (Gregorian), otherwise in BS.
    
    Returns:
        The start date of the fiscal year (Shrawan 1 of the given year).
    
    Example:
        >>> get_fiscal_year_start(2080)
        bikram_sambat.date(2080, 4, 1)  # Shrawan 1, 2080
        
        >>> get_fiscal_year_start(2080, as_ad=True)
        datetime.date(2023, 7, 17)  # Approximate AD date
    """
    if fiscal_year is None:
        fiscal_year = get_fiscal_year()
    
    fy_start_month = get_fiscal_year_start_month()
    fy_start_day = get_fiscal_year_start_day()
    
    bs_date = bikram_sambat.date(fiscal_year, fy_start_month, fy_start_day)
    
    if as_ad:
        return bs_date.togregorian()
    return bs_date


def get_fiscal_year_end(
    fiscal_year: Optional[int] = None,
    as_ad: bool = False
) -> Union[bikram_sambat.date, datetime.date]:
    """
    Get the end date of a fiscal year.
    
    Args:
        fiscal_year: The fiscal year (BS year). If None, uses current fiscal year.
        as_ad: If True, returns the date in AD (Gregorian), otherwise in BS.
    
    Returns:
        The end date of the fiscal year (day before next fiscal year starts).
    
    Example:
        >>> get_fiscal_year_end(2080)
        bikram_sambat.date(2081, 3, 32)  # Last day of Ashad, 2081
    """
    if fiscal_year is None:
        fiscal_year = get_fiscal_year()
    
    # End is the day before the next fiscal year starts
    next_fy_start = get_fiscal_year_start(fiscal_year + 1)
    
    # Go back one day
    bs_end = next_fy_start.togregorian() - datetime.timedelta(days=1)
    bs_end = bikram_sambat.date.fromgregorian(bs_end)
    
    if as_ad:
        return bs_end.togregorian()
    return bs_end


def get_quarter_start(
    fiscal_year: Optional[int] = None,
    quarter: int = 1,
    as_ad: bool = False
) -> Union[bikram_sambat.date, datetime.date]:
    """
    Get the start date of a fiscal quarter.
    
    Args:
        fiscal_year: The fiscal year (BS year). If None, uses current fiscal year.
        quarter: Quarter number (1, 2, 3, or 4).
        as_ad: If True, returns the date in AD (Gregorian), otherwise in BS.
    
    Returns:
        The start date of the specified quarter.
    
    Example:
        >>> get_quarter_start(2080, 1)  # Q1 starts with fiscal year
        bikram_sambat.date(2080, 4, 1)  # Shrawan 1, 2080
        
        >>> get_quarter_start(2080, 2)  # Q2 starts 3 months later
        bikram_sambat.date(2080, 7, 1)  # Kartik 1, 2080
    """
    if quarter not in [1, 2, 3, 4]:
        raise ValueError("Quarter must be 1, 2, 3, or 4")
    
    if fiscal_year is None:
        fiscal_year = get_fiscal_year()
    
    fy_start_month = get_fiscal_year_start_month()
    fy_start_day = get_fiscal_year_start_day()
    
    # Calculate the month for the quarter start
    # Q1: month 4, Q2: month 7, Q3: month 10, Q4: month 1 (next year)
    quarter_offset_months = (quarter - 1) * 3
    start_month = fy_start_month + quarter_offset_months
    start_year = fiscal_year
    
    # Handle year overflow
    if start_month > 12:
        start_month -= 12
        start_year += 1
    
    bs_date = bikram_sambat.date(start_year, start_month, fy_start_day)
    
    if as_ad:
        return bs_date.togregorian()
    return bs_date


def get_quarter_end(
    fiscal_year: Optional[int] = None,
    quarter: int = 1,
    as_ad: bool = False
) -> Union[bikram_sambat.date, datetime.date]:
    """
    Get the end date of a fiscal quarter.
    
    Args:
        fiscal_year: The fiscal year (BS year). If None, uses current fiscal year.
        quarter: Quarter number (1, 2, 3, or 4).
        as_ad: If True, returns the date in AD (Gregorian), otherwise in BS.
    
    Returns:
        The end date of the specified quarter (day before next quarter starts).
    
    Example:
        >>> get_quarter_end(2080, 1)
        bikram_sambat.date(2080, 6, 32)  # Last day of Q1
    """
    if quarter not in [1, 2, 3, 4]:
        raise ValueError("Quarter must be 1, 2, 3, or 4")
    
    if fiscal_year is None:
        fiscal_year = get_fiscal_year()
    
    # End of quarter is the day before the next quarter starts
    if quarter == 4:
        # Q4 ends when next fiscal year starts
        next_start = get_fiscal_year_start(fiscal_year + 1)
    else:
        next_start = get_quarter_start(fiscal_year, quarter + 1)
    
    # Go back one day
    bs_end = next_start.togregorian() - datetime.timedelta(days=1)
    bs_end = bikram_sambat.date.fromgregorian(bs_end)
    
    if as_ad:
        return bs_end.togregorian()
    return bs_end


def get_current_quarter() -> Tuple[int, int]:
    """
    Get the current fiscal year and quarter.
    
    Returns:
        Tuple of (fiscal_year, quarter)
    
    Example:
        >>> get_current_quarter()
        (2080, 2)  # Currently in fiscal year 2080/81, Q2
    """
    today = bikram_sambat.date.today()
    fiscal_year = get_fiscal_year(today)
    
    # Determine which quarter by comparing to quarter start dates
    for q in range(4, 0, -1):
        q_start = get_quarter_start(fiscal_year, q)
        if today >= q_start:
            return (fiscal_year, q)
    
    # Should not reach here, but fallback to Q1
    return (fiscal_year, 1)


def is_in_fiscal_year(
    date: Union[bikram_sambat.date, datetime.date, bikram_sambat.datetime, datetime.datetime],
    fiscal_year: int
) -> bool:
    """
    Check if a date falls within a specific fiscal year.
    
    Args:
        date: The date to check (BS or AD).
        fiscal_year: The fiscal year to check against.
    
    Returns:
        True if the date is in the fiscal year, False otherwise.
    
    Example:
        >>> is_in_fiscal_year(bikram_sambat.date(2080, 8, 15), 2080)
        True  # Date is in fiscal year 2080/81
    """
    date_fy = get_fiscal_year(date)
    return date_fy == fiscal_year


def is_in_quarter(
    date: Union[bikram_sambat.date, datetime.date, bikram_sambat.datetime, datetime.datetime],
    fiscal_year: int,
    quarter: int
) -> bool:
    """
    Check if a date falls within a specific quarter of a fiscal year.
    
    Args:
        date: The date to check (BS or AD).
        fiscal_year: The fiscal year.
        quarter: The quarter number (1, 2, 3, or 4).
    
    Returns:
        True if the date is in the specified quarter, False otherwise.
    
    Example:
        >>> is_in_quarter(bikram_sambat.date(2080, 5, 15), 2080, 1)
        True  # Date is in Q1 of fiscal year 2080/81
    """
    q_start = get_quarter_start(fiscal_year, quarter)
    q_end = get_quarter_end(fiscal_year, quarter)
    
    # Convert date to BS if needed
    if isinstance(date, (datetime.date, datetime.datetime)) and not isinstance(date, (bikram_sambat.date, bikram_sambat.datetime)):
        if isinstance(date, datetime.datetime):
            bs_date = bikram_sambat.datetime.fromgregorian(date).date()
        else:
            bs_date = bikram_sambat.date.fromgregorian(date)
    elif isinstance(date, bikram_sambat.datetime):
        bs_date = date.date()
    else:
        bs_date = date
    
    return q_start <= bs_date <= q_end
