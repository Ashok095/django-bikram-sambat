from rest_framework import serializers
import bikram_sambat

class BSDateField(serializers.DateField):
    def to_internal_value(self, value):
        # Parse the string directly to a Bikram Sambat date object
        try:
            return bikram_sambat.date.from_str(value)
        except ValueError:
            super().fail('invalid')

    def to_representation(self, value):
        # value is a bikram_sambat.date object
        # Convert it to a string representation (YYYY-MM-DD)
        if value:
            return str(value)
        return None

class BSDateTimeField(serializers.DateTimeField):
    def to_internal_value(self, value):
        # Let the parent class handle validation and parsing to a Python datetime object
        try:
            return bikram_sambat.datetime.strptime(value, '%Y-%m-%dT%H:%M:%S')
        except ValueError:
            try:
                return bikram_sambat.datetime.strptime(value, '%Y-%m-%d %H:%M:%S')
            except ValueError:
                super().fail('invalid')

    def to_representation(self, value):
        # value is a bikram_sambat.datetime object
        # Convert it to a string representation
        if value:
            return str(value)
        return None
