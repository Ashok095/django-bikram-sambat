import datetime

import bikram_sambat
from django.db import models
from django.utils import timezone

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
        return bikram_sambat.date.fromgregorian(value)

    def to_python(self, value):
        if value is None:
            return value
        if isinstance(value, bikram_sambat.date):
            return value
        if isinstance(value, str):
            try:
                return bikram_sambat.date.fromisoformat(value)
            except ValueError:
                # Fallback for other formats if needed, or let it fail
                pass
        if isinstance(value, datetime.date):
             return bikram_sambat.date.fromgregorian(value)
        return value

    def get_prep_value(self, value):
        if value is None:
            return value
        if isinstance(value, (bikram_sambat.date, bikram_sambat.datetime)):
            return value.togregorian()
        return value

    def pre_save(self, model_instance, add):
        # Get the current value from the instance
        value = getattr(model_instance, self.attname)
        
        # If auto_now or auto_now_add, get current time
        if self.auto_now or (self.auto_now_add and add):
            value = super().pre_save(model_instance, add)
            # super().pre_save returns AD date, convert to BS
            if isinstance(value, datetime.date) and not isinstance(value, bikram_sambat.date):
                value = bikram_sambat.date.fromgregorian(value)
                setattr(model_instance, self.attname, value)
        else:
            # For non-auto fields, ensure the value is properly converted
            # Convert through to_python to ensure consistent handling
            value = self.to_python(value)
            setattr(model_instance, self.attname, value)
        
        return value



class BSDateTimeField(models.DateTimeField):
    """
    A Django field that stores a Bikram Sambat datetime.

    This field handles the conversion between Python's `datetime.datetime` and
    `bikram_sambat.datetime` objects. Timezone handling is dependent on the
    `bikram-sambat` library's implementation.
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
        return bikram_sambat.datetime.fromgregorian(value)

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
            # Fallback
            try:
                return bikram_sambat.datetime.fromisoformat(value)
            except (ValueError, AttributeError):
                pass
            
        if isinstance(value, datetime.datetime):
            return bikram_sambat.datetime.fromgregorian(value)
        return value

    def get_prep_value(self, value):
        if value is None:
            return value
        if isinstance(value, (bikram_sambat.date, bikram_sambat.datetime)):
            return value.togregorian()
        return value

    def pre_save(self, model_instance, add):
        # Get the current value from the instance
        value = getattr(model_instance, self.attname)
        
        # If auto_now or auto_now_add, get current time
        if self.auto_now or (self.auto_now_add and add):
            value = super().pre_save(model_instance, add)
            # super().pre_save returns AD datetime, convert to BS
            if isinstance(value, datetime.datetime) and not isinstance(value, bikram_sambat.datetime):
                value = bikram_sambat.datetime.fromgregorian(value)
                setattr(model_instance, self.attname, value)
        else:
            # For non-auto fields, ensure the value is properly converted
            # Convert through to_python to ensure consistent handling
            value = self.to_python(value)
            setattr(model_instance, self.attname, value)
        
        return value

BSDateField.register_lookup(lookups.BSYearLookup)
BSDateTimeField.register_lookup(lookups.BSYearLookup)