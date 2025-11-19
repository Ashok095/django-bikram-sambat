import pytest
from rest_framework import serializers
from bikram_sambat_fields.serializers import BSDateField, BSDateTimeField
import bikram_sambat

class TestSerializer(serializers.Serializer):
    date = BSDateField()
    datetime = BSDateTimeField()

def test_serializer_representation():
    bs_date = bikram_sambat.date(2080, 1, 1)
    bs_dt = bikram_sambat.datetime(2080, 1, 1, 10, 0, 0)
    
    serializer = TestSerializer(data={'date': bs_date, 'datetime': bs_dt})
    # We are testing representation, so we manually construct the instance/dict
    data = serializer.to_representation({'date': bs_date, 'datetime': bs_dt})
    
    assert data['date'] == '2080-01-01'
    # Datetime string format might depend on bikram_sambat implementation, usually ISO-like
    assert '2080-01-01' in data['datetime']

def test_serializer_internal_value():
    data = {
        'date': '2080-01-01',
        'datetime': '2080-01-01T10:00:00'
    }
    serializer = TestSerializer(data=data)
    assert serializer.is_valid()
    validated_data = serializer.validated_data
    
    assert isinstance(validated_data['date'], bikram_sambat.date)
    assert validated_data['date'] == bikram_sambat.date(2080, 1, 1)
    
    assert isinstance(validated_data['datetime'], bikram_sambat.datetime)
    assert validated_data['datetime'].year == 2080
