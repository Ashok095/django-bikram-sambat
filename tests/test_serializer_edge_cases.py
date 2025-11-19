import pytest
from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from bikram_sambat_fields.serializers import BSDateField, BSDateTimeField
import bikram_sambat


class TestSerializer(serializers.Serializer):
    """Test serializer with BS fields."""
    date = BSDateField(required=False, allow_null=True)
    datetime = BSDateTimeField(required=False, allow_null=True)


class TestSerializerEdgeCases:
    """Test serializer field edge cases."""
    
    def test_valid_date_serialization(self):
        """Test valid date serialization."""
        bs_date = bikram_sambat.date(2080, 5, 15)
        serializer = TestSerializer(data={'date': bs_date})
        
        representation = serializer.to_representation({'date': bs_date, 'datetime': None})
        assert representation['date'] == '2080-05-15'
    
    def test_valid_datetime_serialization(self):
        """Test valid datetime serialization."""
        bs_dt = bikram_sambat.datetime(2080, 5, 15, 14, 30, 45)
        serializer = TestSerializer(data={'datetime': bs_dt})
        
        representation = serializer.to_representation({'date': None, 'datetime': bs_dt})
        assert '2080-05-15' in representation['datetime']
        assert '14:30:45' in representation['datetime']
    
    def test_null_date_serialization(self):
        """Test null date serialization."""
        serializer = TestSerializer(data={'date': None})
        representation = serializer.to_representation({'date': None, 'datetime': None})
        
        assert representation['date'] is None
        assert representation['datetime'] is None
    
    def test_valid_date_deserialization_iso(self):
        """Test deserializing ISO format date."""
        data = {'date': '2080-05-15'}
        serializer = TestSerializer(data=data)
        
        assert serializer.is_valid()
        assert isinstance(serializer.validated_data['date'], bikram_sambat.date)
        assert serializer.validated_data['date'] == bikram_sambat.date(2080, 5, 15)
    
    def test_valid_datetime_deserialization_t_format(self):
        """Test deserializing T format datetime."""
        data = {'datetime': '2080-05-15T14:30:45'}
        serializer = TestSerializer(data=data)
        
        assert serializer.is_valid()
        assert isinstance(serializer.validated_data['datetime'], bikram_sambat.datetime)
        assert serializer.validated_data['datetime'].year == 2080
        assert serializer.validated_data['datetime'].month == 5
        assert serializer.validated_data['datetime'].day == 15
    
    def test_valid_datetime_deserialization_space_format(self):
        """Test deserializing space format datetime."""
        data = {'datetime': '2080-05-15 14:30:45'}
        serializer = TestSerializer(data=data)
        
        assert serializer.is_valid()
        assert isinstance(serializer.validated_data['datetime'], bikram_sambat.datetime)
    
    def test_invalid_date_format(self):
        """Test invalid date format raises error."""
        data = {'date': 'invalid-date'}
        serializer = TestSerializer(data=data)
        
        assert not serializer.is_valid()
        assert 'date' in serializer.errors
    
    def test_invalid_datetime_format(self):
        """Test invalid datetime format raises error."""
        data = {'datetime': 'not-a-datetime'}
        serializer = TestSerializer(data=data)
        
        assert not serializer.is_valid()
        assert 'datetime' in serializer.errors
    
    def test_empty_string_date(self):
        """Test empty string for date field."""
        data = {'date': ''}
        serializer = TestSerializer(data=data)
        
        # Empty string should be treated as null or error depending on required
        assert serializer.is_valid()  # required=False
        assert serializer.validated_data.get('date') is None
    
    def test_missing_optional_fields(self):
        """Test that optional fields can be omitted."""
        data = {}
        serializer = TestSerializer(data=data)
        
        assert serializer.is_valid()
        assert 'date' not in serializer.validated_data or serializer.validated_data['date'] is None
    
    def test_round_trip_date(self):
        """Test serialization and deserialization round trip for date."""
        original_date = bikram_sambat.date(2080, 7, 22)
        
        # Serialize
        representation = TestSerializer().to_representation({'date': original_date, 'datetime': None})
        date_str = representation['date']
        
        # Deserialize
        serializer = TestSerializer(data={'date': date_str})
        assert serializer.is_valid()
        
        # Should match original
        assert serializer.validated_data['date'] == original_date
    
    def test_round_trip_datetime(self):
        """Test serialization and deserialization round trip for datetime."""
        original_dt = bikram_sambat.datetime(2080, 7, 22, 16, 45, 30)
        
        # Serialize
        representation = TestSerializer().to_representation({'date': None, 'datetime': original_dt})
        dt_str = representation['datetime']
        
        # Deserialize
        serializer = TestSerializer(data={'datetime': dt_str})
        assert serializer.is_valid()
        
        # Should match original (at least date and time components)
        result_dt = serializer.validated_data['datetime']
        assert result_dt.year == original_dt.year
        assert result_dt.month == original_dt.month
        assert result_dt.day == original_dt.day
        assert result_dt.hour == original_dt.hour
        assert result_dt.minute == original_dt.minute


class TestRequiredSerializer(serializers.Serializer):
    """Serializer with required BS fields."""
    date = BSDateField(required=True)
    datetime = BSDateTimeField(required=True)


class TestRequiredFields:
    """Test required field validation."""
    
    def test_missing_required_date(self):
        """Test that missing required date field fails validation."""
        data = {'datetime': '2080-01-01T00:00:00'}
        serializer = TestRequiredSerializer(data=data)
        
        assert not serializer.is_valid()
        assert 'date' in serializer.errors
    
    def test_missing_required_datetime(self):
        """Test that missing required datetime field fails validation."""
        data = {'date': '2080-01-01'}
        serializer = TestRequiredSerializer(data=data)
        
        assert not serializer.is_valid()
        assert 'datetime' in serializer.errors
    
    def test_all_required_fields_present(self):
        """Test that providing all required fields passes validation."""
        data = {
            'date': '2080-01-01',
            'datetime': '2080-01-01T00:00:00'
        }
        serializer = TestRequiredSerializer(data=data)
        
        assert serializer.is_valid()
