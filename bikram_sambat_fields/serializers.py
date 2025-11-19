from rest_framework import serializers
import bikram_sambat

class BSDateField(serializers.DateField):
    def to_internal_value(self, value):
        # Handle empty string
        if value == '' or value is None:
            return None
            
        # Parse the string directly to a Bikram Sambat date object
        try:
            return bikram_sambat.date.fromisoformat(value)
        except (ValueError, TypeError, AttributeError):
            self.fail('invalid', format='YYYY-MM-DD')

    def to_representation(self, value):
        # value is a bikram_sambat.date object
        # Convert it to a string representation (YYYY-MM-DD)
        if value:
            return str(value)
        return None

class BSDateTimeField(serializers.DateTimeField):
    def to_internal_value(self, value):
        # Handle empty string
        if value == '' or value is None:
            return None
            
        # Let the parent class handle validation and parsing to a Python datetime object
        try:
            return bikram_sambat.datetime.strptime(value, '%Y-%m-%dT%H:%M:%S')
        except (ValueError, TypeError, AttributeError):
            try:
                return bikram_sambat.datetime.strptime(value, '%Y-%m-%d %H:%M:%S')
            except (ValueError, TypeError, AttributeError):
                try:
                    return bikram_sambat.datetime.fromisoformat(value)
                except (ValueError, TypeError, AttributeError):
                    self.fail('invalid', format='YYYY-MM-DDTHH:MM:SS')

    def to_representation(self, value):
        # value is a bikram_sambat.datetime object
        # Convert it to a string representation
        if value:
            return str(value)
        return None


