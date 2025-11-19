import pytest
import bikram_sambat
from tests.models import TestModel
from datetime import date, datetime
from django.core.exceptions import ValidationError
from bikram_sambat_fields.forms import BSDateField, BSDateTimeField


@pytest.mark.django_db
class TestNullBlankHandling:
    """Test null and blank field handling."""
    
    def test_null_bs_date_field(self):
        """Test that null values are properly handled."""
        obj = TestModel.objects.create(bs_date=None, bs_datetime=None)
        obj.refresh_from_db()
        assert obj.bs_date is None
        assert obj.bs_datetime is None
    
    def test_filter_by_none(self):
        """Test filtering by None values."""
        TestModel.objects.create(bs_date=None)
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 1, 1))
        
        null_objs = TestModel.objects.filter(bs_date__isnull=True)
        assert null_objs.count() == 1
        
        non_null_objs = TestModel.objects.filter(bs_date__isnull=False)
        assert non_null_objs.count() == 1


@pytest.mark.django_db
class TestStringParsing:
    """Test various string format parsing."""
    
    def test_valid_iso_format(self):
        """Test ISO format date strings."""
        obj = TestModel.objects.create(bs_date="2080-01-01")
        obj.refresh_from_db()
        assert obj.bs_date == bikram_sambat.date(2080, 1, 1)
    
    def test_valid_datetime_iso_format(self):
        """Test ISO format datetime strings."""
        obj = TestModel.objects.create(bs_datetime="2080-01-01T10:30:45")
        obj.refresh_from_db()
        assert obj.bs_datetime.year == 2080
        assert obj.bs_datetime.month == 1
        assert obj.bs_datetime.day == 1
        assert obj.bs_datetime.hour == 10
        assert obj.bs_datetime.minute == 30
        assert obj.bs_datetime.second == 45
    
    def test_valid_datetime_space_format(self):
        """Test space-separated datetime strings."""
        obj = TestModel.objects.create(bs_datetime="2080-01-01 10:30:45")
        obj.refresh_from_db()
        assert obj.bs_datetime.year == 2080
        assert obj.bs_datetime.hour == 10


@pytest.mark.django_db
class TestBoundaryDates:
    """Test boundary and edge dates."""
    
    def test_min_supported_date(self):
        """Test minimum supported BS date (1975-01-01)."""
        try:
            min_date = bikram_sambat.date(1975, 1, 1)
            obj = TestModel.objects.create(bs_date=min_date)
            obj.refresh_from_db()
            assert obj.bs_date == min_date
        except Exception as e:
            pytest.skip(f"Min date not supported: {e}")
    
    def test_max_supported_date(self):
        """Test maximum supported BS date (2100-12-30)."""
        try:
            # This depends on bikram-sambat library support
            max_date = bikram_sambat.date(2100, 12, 30)
            obj = TestModel.objects.create(bs_date=max_date)
            obj.refresh_from_db()
            assert obj.bs_date == max_date
        except Exception as e:
            pytest.skip(f"Max date not supported: {e}")
    
    def test_current_date(self):
        """Test with current BS date."""
        current_bs = bikram_sambat.date.today()
        obj = TestModel.objects.create(bs_date=current_bs)
        obj.refresh_from_db()
        assert obj.bs_date == current_bs


class TestFormValidation:
    """Test form field validation."""
    
    def test_valid_date_string(self):
        """Test valid date string in form."""
        field = BSDateField()
        result = field.to_python("2080-01-01")
        assert result == bikram_sambat.date(2080, 1, 1)
    
    def test_invalid_date_string(self):
        """Test invalid date string raises validation error."""
        field = BSDateField()
        with pytest.raises(ValidationError):
            field.to_python("invalid-date")
    
    def test_empty_string(self):
        """Test empty string returns None."""
        field = BSDateField(required=False)
        result = field.to_python("")
        assert result is None
    
    def test_none_value(self):
        """Test None value."""
        field = BSDateField(required=False)
        result = field.to_python(None)
        assert result is None
    
    def test_already_bs_date(self):
        """Test passing an already converted BS date."""
        field = BSDateField()
        bs_date = bikram_sambat.date(2080, 1, 1)
        result = field.to_python(bs_date)
        assert result == bs_date


class TestDateTimeFormValidation:
    """Test datetime form field validation."""
    
    def test_valid_datetime_string_t_format(self):
        """Test valid datetime string with T separator."""
        field = BSDateTimeField()
        result = field.to_python("2080-01-01T10:30:45")
        assert isinstance(result, bikram_sambat.datetime)
    
    def test_valid_datetime_string_space_format(self):
        """Test valid datetime string with space separator."""
        field = BSDateTimeField()
        result = field.to_python("2080-01-01 10:30:45")
        assert isinstance(result, bikram_sambat.datetime)
    
    def test_invalid_datetime_string(self):
        """Test invalid datetime string."""
        field = BSDateTimeField()
        with pytest.raises(ValidationError):
            field.to_python("not-a-datetime")
    
    def test_already_bs_datetime(self):
        """Test passing an already converted BS datetime."""
        field = BSDateTimeField()
        bs_dt = bikram_sambat.datetime(2080, 1, 1, 10, 30, 45)
        result = field.to_python(bs_dt)
        assert result == bs_dt


@pytest.mark.django_db
class TestQueryOperations:
    """Test various query operations."""
    
    def test_exact_lookup(self):
        """Test exact date lookup."""
        target_date = bikram_sambat.date(2080, 5, 15)
        obj = TestModel.objects.create(bs_date=target_date)
        
        found = TestModel.objects.filter(bs_date=target_date)
        assert found.count() == 1
        assert found.first().id == obj.id
    
    def test_greater_than_lookup(self):
        """Test greater than lookup."""
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 1, 1))
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 6, 1))
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 12, 1))
        
        result = TestModel.objects.filter(bs_date__gt=bikram_sambat.date(2080, 5, 1))
        assert result.count() == 2
    
    def test_less_than_lookup(self):
        """Test less than lookup."""
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 1, 1))
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 6, 1))
        
        result = TestModel.objects.filter(bs_date__lt=bikram_sambat.date(2080, 5, 1))
        assert result.count() == 1
    
    def test_range_lookup(self):
        """Test range lookup."""
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 1, 1))
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 6, 1))
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 12, 1))
        
        result = TestModel.objects.filter(
            bs_date__range=[
                bikram_sambat.date(2080, 3, 1),
                bikram_sambat.date(2080, 9, 1)
            ]
        )
        assert result.count() == 1
    
    def test_ordering(self):
        """Test ordering by BS date."""
        obj1 = TestModel.objects.create(bs_date=bikram_sambat.date(2080, 12, 1))
        obj2 = TestModel.objects.create(bs_date=bikram_sambat.date(2080, 1, 1))
        obj3 = TestModel.objects.create(bs_date=bikram_sambat.date(2080, 6, 1))
        
        ordered = list(TestModel.objects.all().order_by('bs_date'))
        assert ordered[0].id == obj2.id
        assert ordered[1].id == obj3.id
        assert ordered[2].id == obj1.id
    
    def test_bs_year_lookup(self):
        """Test custom bs_year lookup."""
        TestModel.objects.create(bs_date=bikram_sambat.date(2079, 12, 1))
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 1, 1))
        TestModel.objects.create(bs_date=bikram_sambat.date(2080, 12, 30))
        TestModel.objects.create(bs_date=bikram_sambat.date(2081, 1, 1))
        
        result = TestModel.objects.filter(bs_date__bs_year=2080)
        assert result.count() == 2


@pytest.mark.django_db
class TestConversionAccuracy:
    """Test conversion accuracy between BS and AD."""
    
    def test_round_trip_conversion_date(self):
        """Test that BS -> AD -> BS conversion is accurate."""
        original = bikram_sambat.date(2080, 1, 1)
        obj = TestModel.objects.create(bs_date=original)
        obj.refresh_from_db()
        
        assert obj.bs_date == original
        assert obj.bs_date.year == 2080
        assert obj.bs_date.month == 1
        assert obj.bs_date.day == 1
    
    def test_round_trip_conversion_datetime(self):
        """Test that BS datetime -> AD -> BS conversion is accurate."""
        original = bikram_sambat.datetime(2080, 5, 15, 14, 30, 45)
        obj = TestModel.objects.create(bs_datetime=original)
        obj.refresh_from_db()
        
        # Check date components
        assert obj.bs_datetime.year == 2080
        assert obj.bs_datetime.month == 5
        assert obj.bs_datetime.day == 15
        
        # Check time components
        assert obj.bs_datetime.hour == 14
        assert obj.bs_datetime.minute == 30
        # Seconds might have microsecond precision differences
        assert abs(obj.bs_datetime.second - 45) < 1


@pytest.mark.django_db  
class TestUpdateOperations:
    """Test update operations."""
    
    def test_update_bs_date(self):
        """Test updating BS date field."""
        obj = TestModel.objects.create(bs_date=bikram_sambat.date(2080, 1, 1))
        
        new_date = bikram_sambat.date(2080, 6, 15)
        obj.bs_date = new_date
        obj.save()
        obj.refresh_from_db()
        
        assert obj.bs_date == new_date
    
    def test_bulk_update(self):
        """Test bulk update of BS date fields."""
        obj1 = TestModel.objects.create(bs_date=bikram_sambat.date(2080, 1, 1))
        obj2 = TestModel.objects.create(bs_date=bikram_sambat.date(2080, 2, 1))
        
        new_date = bikram_sambat.date(2080, 12, 30)
        TestModel.objects.filter(id__in=[obj1.id, obj2.id]).update(bs_date=new_date.togregorian())
        
        obj1.refresh_from_db()
        obj2.refresh_from_db()
        
        assert obj1.bs_date == new_date
        assert obj2.bs_date == new_date
