from django import forms
import bikram_sambat

class BSDateField(forms.DateField):
    def clean(self, value):
        python_date = super().clean(value)
        if python_date is None:
            return None
        return bikram_sambat.date.from_ad(python_date)

class BSDateTimeField(forms.DateTimeField):
    def clean(self, value):
        python_datetime = super().clean(value)
        if python_datetime is None:
            return None
        return bikram_sambat.datetime.from_ad(python_datetime)
