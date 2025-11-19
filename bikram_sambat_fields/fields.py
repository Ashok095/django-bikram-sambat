import datetime

import bikram_sambat
from django.db import models

from . import forms, lookups, widgets


class BSDateField(models.DateField):
    def formfield(self, **kwargs):
        return super().formfield(**{
            'form_class': forms.BSDateField,
            'widget': widgets.BSDateInput,
            **kwargs,
        })

    def from_db_value(self, value, expression, connection):
        if value is None:
            return value
        if isinstance(value, datetime.datetime):
            value = value.date()
        return bikram_sambat.date.from_ad(value)

    def to_python(self, value):
        if value is None:
            return value
        if isinstance(value, bikram_sambat.date):
            return value
        if isinstance(value, str):
            return bikram_sambat.date.from_str(value)
        return bikram_sambat.date.from_ad(value)

    def get_prep_value(self, value):
        if value is None:
            return value
        if isinstance(value, (bikram_sambat.date, bikram_sambat.datetime)):
            return value.to_ad()
        return value


class BSDateTimeField(models.DateTimeField):
    """
    A Django field that stores a Bikram Sambat datetime.

    This field handles the conversion between Python's `datetime.datetime` and
    `bikram_sambat.datetime` objects. Timezone handling is dependent on the
    `bikram-sambat` library's implementation of `from_ad` and `to_ad`.
    """
    def formfield(self, **kwargs):
        return super().formfield(**{
            'form_class': forms.BSDateTimeField,
            'widget': widgets.BSDateTimeInput,
            **kwargs,
        })

    def from_db_value(self, value, expression, connection):
        if value is None:
            return value
        return bikram_sambat.datetime.from_ad(value)

    def to_python(self, value):
        if value is None:
            return value
        if isinstance(value, bikram_sambat.datetime):
            return value
        if isinstance(value, str):
            try:
                return bikram_sambat.datetime.strptime(value, '%Y-%m-%d %H:%M:%S')
            except ValueError:
                try:
                    return bikram_sambat.datetime.strptime(value, '%Y-%m-%dT%H:%M:%S')
                except ValueError:
                    pass
            return bikram_sambat.datetime.from_str(value) # Fallback if from_str exists or error

    def get_prep_value(self, value):
        if value is None:
            return value
        if isinstance(value, (bikram_sambat.date, bikram_sambat.datetime)):
            return value.to_ad()
        return value

BSDateField.register_lookup(lookups.BSYearLookup)
BSDateTimeField.register_lookup(lookups.BSYearLookup)