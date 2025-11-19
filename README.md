# Django Bikram Sambat Fields

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Django Version](https://img.shields.io/badge/django-4.2%2B-green.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A comprehensive Django package providing **native Bikram Sambat (BS) date and datetime fields** for Django models, forms, and Django REST Framework serializers. Includes powerful **fiscal year utilities** for working with Nepali fiscal years and quarters.

## ✨ Features

- 🎯 **Native Django Integration**: Model fields, form fields, and DRF serializers for BS dates
- 📅 **Automatic Conversion**: Seamless conversion between Gregorian (AD) and Bikram Sambat calendars
- 🔍 **Query Support**: Filter, order, and lookup BS dates just like regular Django date fields
- 📊 **Fiscal Year Utilities**: Built-in support for fiscal years and quarters (FY starts Shrawan 1)
- ⚙️ **Configurable**: Customize fiscal year start via Django settings
- ✅ **Well-Tested**: 82+ comprehensive tests ensuring reliability
- 📖 **Fully Documented**: Extensive documentation with examples

## 📦 Installation

```bash
pip install django-bikram-sambat
```

Add to your `INSTALLED_APPS`:

```python
# settings.py
INSTALLED_APPS = [
    # ...
    'bikram_sambat_fields',
]
```

## 🚀 Quick Start

### Model Fields

```python
from django.db import models
from bikram_sambat_fields import BSDateField, BSDateTimeField

class Event(models.Model):
    name = models.CharField(max_length=100)
    event_date = BSDateField()  # Bikram Sambat date
    created_at = BSDateTimeField(auto_now_add=True)
    updated_at = BSDateTimeField(auto_now=True)
```

**Using the model:**

```python
import bikram_sambat

# Create with BS date
event = Event.objects.create(
    name="Dashain 2080",
    event_date=bikram_sambat.date(2080, 7, 10)  # Kartik 10, 2080
)

# Or use string
event = Event.objects.create(
    name="New Year",
    event_date="2081-01-01"  # Baisakh 1, 2081
)

# Query with BS dates
events = Event.objects.filter(event_date__gte=bikram_sambat.date(2080, 1, 1))
events = Event.objects.filter(event_date__bs_year=2080)  # Custom lookup
```

### Form Fields

```python
from django import forms
from bikram_sambat_fields import BSDateFormField, BSDateTimeFormField

class EventForm(forms.Form):
    event_date = BSDateFormField()
    event_time = BSDateTimeFormField(required=False)

# In your view
form = EventForm(data={'event_date': '2080-01-01'})
if form.is_valid():
    bs_date = form.cleaned_data['event_date']  # bikram_sambat.date object
```

### DRF Serializers

```python
from rest_framework import serializers
from bikram_sambat_fields import BSDateSerializerField, BSDateTimeSerializerField

class EventSerializer(serializers.ModelSerializer):
    event_date = BSDateSerializerField()
    created_at = BSDateTimeSerializerField(read_only=True)
    
    class Meta:
        model = Event
        fields = ['name', 'event_date', 'created_at']

# API Input/Output
{
    "name": "Dashain 2080",
    "event_date": "2080-07-10",  # BS date as string
    "created_at": "2080-11-15T14:30:00"  # BS datetime as string
}
```

## 📊 Fiscal Year Utilities

Nepal's fiscal year starts on **Shrawan 1** (month 4, day 1) and ends on **Ashad 32** (month 3, last day).

```python
from bikram_sambat_fields import fiscal
import bikram_sambat

# Get fiscal year for a date
date = bikram_sambat.date(2080, 8, 15)  # Kartik 15, 2080
fy = fiscal.get_fiscal_year(date)  # Returns: 2080 (FY 2080/81)

# Get fiscal year boundaries
start = fiscal.get_fiscal_year_start(2080)  # 2080-04-01 (Shrawan 1, 2080)
end = fiscal.get_fiscal_year_end(2080)      # 2081-03-32 (Ashad 32, 2081)

# Get as Gregorian dates
start_ad = fiscal.get_fiscal_year_start(2080, as_ad=True)  # datetime.date

# Work with quarters (Q1, Q2, Q3, Q4)
q1_start = fiscal.get_quarter_start(2080, 1)  # Shrawan 1
q2_start = fiscal.get_quarter_start(2080, 2)  # Kartik 1
q3_start = fiscal.get_quarter_start(2080, 3)  # Magh 1
q4_start = fiscal.get_quarter_start(2080, 4)  # Baisakh 1 (next year)

# Get current fiscal year and quarter
fy, quarter = fiscal.get_current_quarter()  # (2082, 3)

# Check if a date falls in a fiscal year or quarter
is_in_fy = fiscal.is_in_fiscal_year(date, 2080)  # True
is_in_q2 = fiscal.is_in_quarter(date, 2080, 2)   # True
```

## 🔧 Configuration

Customize fiscal year settings in your Django settings:

```python
# settings.py

# Fiscal year start (default: Shrawan 1)
BS_FISCAL_YEAR_START_MONTH = 4  # Shrawan
BS_FISCAL_YEAR_START_DAY = 1
```

## 📚 Advanced Examples

### Querying with Date Ranges

```python
from django.db.models import Q
import bikram_sambat

# Get all events in a fiscal year
fy_start = fiscal.get_fiscal_year_start(2080, as_ad=True)
fy_end = fiscal.get_fiscal_year_end(2080, as_ad=True)
events = Event.objects.filter(event_date__range=[fy_start, fy_end])

# Get events in Q2 of FY 2080/81
q2_start = fiscal.get_quarter_start(2080, 2, as_ad=True)
q2_end = fiscal.get_quarter_end(2080, 2, as_ad=True)
q2_events = Event.objects.filter(event_date__range=[q2_start, q2_end])
```

### Admin Integration

```python
from django.contrib import admin
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['name', 'event_date', 'created_at']
    list_filter = ['event_date']
    date_hierarchy = 'event_date'
```

The BS date fields work seamlessly with Django admin!

### Custom Queryset Methods

```python
class EventQuerySet(models.QuerySet):
    def in_fiscal_year(self, fiscal_year):
        """Filter events in a specific fiscal year."""
        start = fiscal.get_fiscal_year_start(fiscal_year, as_ad=True)
        end = fiscal.get_fiscal_year_end(fiscal_year, as_ad=True)
        return self.filter(event_date__range=[start, end])
    
    def in_quarter(self, fiscal_year, quarter):
        """Filter events in a specific quarter."""
        start = fiscal.get_quarter_start(fiscal_year, quarter, as_ad=True)
        end = fiscal.get_quarter_end(fiscal_year, quarter, as_ad=True)
        return self.filter(event_date__range=[start, end])

class Event(models.Model):
    # ... fields ...
    objects = EventQuerySet.as_manager()

# Usage
events_fy2080 = Event.objects.in_fiscal_year(2080)
events_q2 = Event.objects.in_quarter(2080, 2)
```

## 🎓 Documentation

For detailed documentation, visit our [documentation site](https://django-bikram-sambat.readthedocs.io/) or see the [docs/](docs/) directory:

- [Installation Guide](docs/installation.rst)
- [Model Fields Guide](docs/model-fields.md)
- [Form Fields Guide](docs/form-fields.md)
- [Serializer Fields Guide](docs/serializer-fields.md)
- [Fiscal Year Utilities](docs/fiscal-year.md)
- [API Reference](docs/api-reference.md)
- [Examples & Recipes](docs/examples.md)

## 🐛 Requirements

- Python 3.8+
- Django 4.2+
- djangorestframework 3.14+ (optional, for DRF serializers)
- bikram-sambat

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built on top of the excellent [bikram-sambat](https://pypi.org/project/bikram-sambat/) Python library
- Inspired by the need for better Bikram Sambat support in Django projects

## 📞 Support

If you encounter any issues or have questions:
- Open an [issue](https://github.com/yourusername/django-bikram-sambat/issues)
- Check the [documentation](docs/)
- Review the [examples](docs/examples.md)

---

Made with ❤️ for the Nepali Django community
