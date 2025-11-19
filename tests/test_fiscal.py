import pytest
import bikram_sambat
import datetime
from bikram_sambat_fields import fiscal
from bikram_sambat_fields.config import get_fiscal_year_start_month, get_fiscal_year_start_day


class TestFiscalYearCalculation:
    """Test fiscal year calculation."""
    
    def test_get_fiscal_year_before_shrawan(self):
        """Test fiscal year for a date before Shrawan 1."""
        # Baisakh 15, 2080 is before Shrawan 1, 2080
        # So it should be in fiscal year 2079/80
        date = bikram_sambat.date(2080, 1, 15)
        fy = fiscal.get_fiscal_year(date)
        assert fy == 2079
    
    def test_get_fiscal_year_after_shrawan(self):
        """Test fiscal year for a date after Shrawan 1."""
        # Kartik 15, 2080 is after Shrawan 1, 2080
        # So it should be in fiscal year 2080/81
        date = bikram_sambat.date(2080, 7, 15)
        fy = fiscal.get_fiscal_year(date)
        assert fy == 2080
    
    def test_get_fiscal_year_on_shrawan_1(self):
        """Test fiscal year for Shrawan 1 (fiscal year start)."""
        date = bikram_sambat.date(2080, 4, 1)
        fy = fiscal.get_fiscal_year(date)
        assert fy == 2080
    
    def test_get_fiscal_year_with_ad_date(self):
        """Test getting fiscal year from AD date."""
        # Convert a known BS date to AD and test
        bs_date = bikram_sambat.date(2080, 5, 15)
        ad_date = bs_date.togregorian()
        fy = fiscal.get_fiscal_year(ad_date)
        assert fy == 2080
    
    def test_get_fiscal_year_current(self):
        """Test getting current fiscal year."""
        fy = fiscal.get_fiscal_year()
        assert isinstance(fy, int)
        assert fy > 2070  # Sanity check


class TestFiscalYearStartEnd:
    """Test fiscal year start and end dates."""
    
    def test_get_fiscal_year_start_bs(self):
        """Test getting fiscal year start in BS."""
        start = fiscal.get_fiscal_year_start(2080)
        assert isinstance(start, bikram_sambat.date)
        assert start.year == 2080
        assert start.month == 4  # Shrawan
        assert start.day == 1
    
    def test_get_fiscal_year_start_ad(self):
        """Test getting fiscal year start in AD."""
        start = fiscal.get_fiscal_year_start(2080, as_ad=True)
        assert isinstance(start, datetime.date)
        # Should be around mid-July 2023
    
    def test_get_fiscal_year_end_bs(self):
        """Test getting fiscal year end in BS."""
        end = fiscal.get_fiscal_year_end(2080)
        assert isinstance(end, bikram_sambat.date)
        # End should be in year 2081, month 3 (Ashad)
        assert end.year == 2081
        assert end.month == 3
    
    def test_get_fiscal_year_end_ad(self):
        """Test getting fiscal year end in AD."""
        end = fiscal.get_fiscal_year_end(2080, as_ad=True)
        assert isinstance(end, datetime.date)
    
    def test_fiscal_year_span(self):
        """Test that fiscal year spans 12 months."""
        start = fiscal.get_fiscal_year_start(2080)
        end = fiscal.get_fiscal_year_end(2080)
        
        # Verify end is after start
        assert end.togregorian() > start.togregorian()
        
        # Roughly 365 days (can vary slightly due to calendar differences)
        days_diff = (end.togregorian() - start.togregorian()).days
        assert 360 <= days_diff <= 370


class TestQuarterCalculations:
    """Test quarter start and end calculations."""
    
    def test_q1_start(self):
        """Test Q1 start equals fiscal year start."""
        fy_start = fiscal.get_fiscal_year_start(2080)
        q1_start = fiscal.get_quarter_start(2080, 1)
        assert q1_start == fy_start
    
    def test_q2_start(self):
        """Test Q2 start is 3 months after fiscal year start."""
        q2_start = fiscal.get_quarter_start(2080, 2)
        assert q2_start.year == 2080
        assert q2_start.month == 7  # Kartik (month 4 + 3)
        assert q2_start.day == 1
    
    def test_q3_start(self):
        """Test Q3 start is 6 months after fiscal year start."""
        q3_start = fiscal.get_quarter_start(2080, 3)
        assert q3_start.year == 2080
        assert q3_start.month == 10  # Magh (month 4 + 6)
        assert q3_start.day == 1
    
    def test_q4_start(self):
        """Test Q4 start wraps to next year."""
        q4_start = fiscal.get_quarter_start(2080, 4)
        assert q4_start.year == 2081  # Wraps to next year
        assert q4_start.month == 1  # Baisakh (month 4 + 9 - 12)
        assert q4_start.day == 1
    
    def test_q1_end(self):
        """Test Q1 end is before Q2 start."""
        q1_end = fiscal.get_quarter_end(2080, 1)
        q2_start = fiscal.get_quarter_start(2080, 2)
        
        # Q1 end should be one day before Q2 start
        assert (q1_end.togregorian() + datetime.timedelta(days=1)) == q2_start.togregorian()
    
    def test_q4_end(self):
        """Test Q4 end is before next fiscal year start."""
        q4_end = fiscal.get_quarter_end(2080, 4)
        next_fy_start = fiscal.get_fiscal_year_start(2081)
        
        # Q4 end should be one day before next FY start
        assert (q4_end.togregorian() + datetime.timedelta(days=1)) == next_fy_start.togregorian()
    
    def test_quarter_as_ad(self):
        """Test getting quarter start/end in AD."""
        q1_start_ad = fiscal.get_quarter_start(2080, 1, as_ad=True)
        q1_end_ad = fiscal.get_quarter_end(2080, 1, as_ad=True)
        
        assert isinstance(q1_start_ad, datetime.date)
        assert isinstance(q1_end_ad, datetime.date)
        assert q1_end_ad > q1_start_ad
    
    def test_invalid_quarter(self):
        """Test that invalid quarter numbers raise ValueError."""
        with pytest.raises(ValueError):
            fiscal.get_quarter_start(2080, 0)
        
        with pytest.raises(ValueError):
            fiscal.get_quarter_start(2080, 5)
        
        with pytest.raises(ValueError):
            fiscal.get_quarter_end(2080, 0)
    
    def test_all_quarters_span_fiscal_year(self):
        """Test that all 4 quarters together span the entire fiscal year."""
        q1_start = fiscal.get_quarter_start(2080, 1)
        q4_end = fiscal.get_quarter_end(2080, 4)
        
        fy_start = fiscal.get_fiscal_year_start(2080)
        fy_end = fiscal.get_fiscal_year_end(2080)
        
        assert q1_start == fy_start
        assert q4_end == fy_end


class TestCurrentQuarter:
    """Test current quarter detection."""
    
    def test_get_current_quarter(self):
        """Test getting current quarter."""
        fy, quarter = fiscal.get_current_quarter()
        
        assert isinstance(fy, int)
        assert quarter in [1, 2, 3, 4]
        
        # Verify the result makes sense
        today = bikram_sambat.date.today()
        assert fiscal.is_in_quarter(today, fy, quarter)


class TestDateChecks:
    """Test date checking utilities."""
    
    def test_is_in_fiscal_year_true(self):
        """Test date is in specified fiscal year."""
        date = bikram_sambat.date(2080, 8, 15)  # Kartik 15, 2080
        assert fiscal.is_in_fiscal_year(date, 2080)
    
    def test_is_in_fiscal_year_false(self):
        """Test date is not in specified fiscal year."""
        date = bikram_sambat.date(2080, 2, 15)  # Jestha 15, 2080
        assert not fiscal.is_in_fiscal_year(date, 2080)
        assert fiscal.is_in_fiscal_year(date, 2079)
    
    def test_is_in_fiscal_year_with_ad_date(self):
        """Test checking AD date against fiscal year."""
        bs_date = bikram_sambat.date(2080, 8, 15)
        ad_date = bs_date.togregorian()
        assert fiscal.is_in_fiscal_year(ad_date, 2080)
    
    def test_is_in_quarter_q1(self):
        """Test date is in Q1."""
        # Shrawan 15, 2080 should be in Q1 of FY 2080/81
        date = bikram_sambat.date(2080, 4, 15)
        assert fiscal.is_in_quarter(date, 2080, 1)
        assert not fiscal.is_in_quarter(date, 2080, 2)
    
    def test_is_in_quarter_q2(self):
        """Test date is in Q2."""
        # Kartik 15, 2080 should be in Q2 of FY 2080/81
        date = bikram_sambat.date(2080, 7, 15)
        assert fiscal.is_in_quarter(date, 2080, 2)
        assert not fiscal.is_in_quarter(date, 2080, 1)
    
    def test_is_in_quarter_q3(self):
        """Test date is in Q3."""
        # Magh 15, 2080 should be in Q3 of FY 2080/81
        date = bikram_sambat.date(2080, 10, 15)
        assert fiscal.is_in_quarter(date, 2080, 3)
        assert not fiscal.is_in_quarter(date, 2080, 2)
    
    def test_is_in_quarter_q4(self):
        """Test date is in Q4."""
        # Baisakh 15, 2081 should be in Q4 of FY 2080/81
        date = bikram_sambat.date(2081, 1, 15)
        assert fiscal.is_in_quarter(date, 2080, 4)
        assert not fiscal.is_in_quarter(date, 2080, 3)
    
    def test_is_in_quarter_with_ad_date(self):
        """Test checking AD date against quarter."""
        bs_date = bikram_sambat.date(2080, 4, 15)
        ad_date = bs_date.togregorian()
        assert fiscal.is_in_quarter(ad_date, 2080, 1)


class TestEdgeCases:
    """Test edge cases in fiscal year calculations."""
    
    def test_fiscal_year_boundary_day_before(self):
        """Test day before fiscal year start."""
        # Ashad 32, 2080 (day before Shrawan 1, 2080)
        bs_start = bikram_sambat.date(2080, 4, 1)
        day_before = bs_start.togregorian() - datetime.timedelta(days=1)
        day_before_bs = bikram_sambat.date.fromgregorian(day_before)
        
        fy = fiscal.get_fiscal_year(day_before_bs)
        assert fy == 2079
    
    def test_fiscal_year_boundary_day_on(self):
        """Test fiscal year start day itself."""
        date = bikram_sambat.date(2080, 4, 1)
        fy = fiscal.get_fiscal_year(date)
        assert fy == 2080
    
    def test_fiscal_year_boundary_day_after(self):
        """Test day after fiscal year start."""
        date = bikram_sambat.date(2080, 4, 2)
        fy = fiscal.get_fiscal_year(date)
        assert fy == 2080
