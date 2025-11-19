"""
Configuration settings for Bikram Sambat fields.

This module contains configurable settings that can be overridden in your Django settings.
"""

# Default fiscal year start month and day in Bikram Sambat calendar
# Fiscal year typically starts on Shrawan 1 (month 4, day 1)
DEFAULT_FISCAL_YEAR_START_MONTH = 4
DEFAULT_FISCAL_YEAR_START_DAY = 1


def get_fiscal_year_start_month():
    """Get the fiscal year start month from Django settings or use default."""
    try:
        from django.conf import settings
        return getattr(settings, 'BS_FISCAL_YEAR_START_MONTH', DEFAULT_FISCAL_YEAR_START_MONTH)
    except ImportError:
        return DEFAULT_FISCAL_YEAR_START_MONTH


def get_fiscal_year_start_day():
    """Get the fiscal year start day from Django settings or use default."""
    try:
        from django.conf import settings
        return getattr(settings, 'BS_FISCAL_YEAR_START_DAY', DEFAULT_FISCAL_YEAR_START_DAY)
    except ImportError:
        return DEFAULT_FISCAL_YEAR_START_DAY
