from django import forms
from django.core.exceptions import ValidationError
import bikram_sambat

class BSDateField(forms.DateField):
    def to_python(self, value):
        if value in self.empty_values:
            return None
        if isinstance(value, bikram_sambat.date):
            return value
        try:
            return bikram_sambat.date.fromisoformat(value)
        except (ValueError, TypeError):
            raise ValidationError(self.error_messages['invalid'], code='invalid')

class BSDateTimeField(forms.DateTimeField):
    def to_python(self, value):
        if value in self.empty_values:
            return None
        if isinstance(value, bikram_sambat.datetime):
            return value
        try:
            # Try parsing with seconds
            return bikram_sambat.datetime.strptime(value, '%Y-%m-%d %H:%M:%S')
        except (ValueError, TypeError):
            try:
                # Try parsing without seconds or other formats if needed
                return bikram_sambat.datetime.fromisoformat(value)
            except (ValueError, TypeError):
                raise ValidationError(self.error_messages['invalid'], code='invalid')

