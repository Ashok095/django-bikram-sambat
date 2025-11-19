# Form Fields Guide

This guide covers using Bikram Sambat date and datetime fields in Django forms.

## Quick Start

```python
from django import forms
from bikram_sambat_fields import BSDateFormField, BSDateTimeFormField

class EventForm(forms.Form):
    name = forms.CharField(max_length=200)
    event_date = BSDateFormField()
    event_time = BSDateTimeFormField(required=False)

# In your view
form = EventForm(data={
    'name': 'Dashain 2080',
    'event_date': '2080-07-10'
})

if form.is_valid():
    event_date = form.cleaned_data['event_date']  # bikram_sambat.date object
    print(event_date)  # 2080-07-10
```

## BSDateFormField

Form field for Bikram Sambat dates.

### Basic Usage

```python
from bikram_sambat_fields import BSDateFormField

class EventForm(forms.Form):
    event_date = BSDateFormField()
```

### Field Options

```python
class EventForm(forms.Form):
    # Required field
    event_date = BSDateFormField(required=True)
    
    # Optional field
    optional_date = BSDateFormField(required=False)
    
    # With label and help text
    important_date = BSDateFormField(
        label="Important Date (BS)",
        help_text="Enter date in BS format (YYYY-MM-DD)",
        required=True
    )
    
    # With initial value
    import bikram_sambat
    default_date = BSDateFormField(
        initial=bikram_sambat.date.today()
    )
```

### Validation

The field accepts:
- BS date strings in ISO format: `"2080-07-10"`
- `bikram_sambat.date` objects

```python
# Valid inputs
form = EventForm(data={'event_date': '2080-01-01'})  # ✅
form = EventForm(data={'event_date': bikram_sambat.date(2080, 1, 1)})  # ✅

# Invalid inputs
form = EventForm(data={'event_date': 'invalid'})  # ❌ ValidationError
form = EventForm(data={'event_date': '2080-13-01'})  # ❌ Invalid month
```

### Customizing Error Messages

```python
class EventForm(forms.Form):
    event_date = BSDateFormField(
        error_messages={
            'required': 'कृपया मिति प्रविष्ट गर्नुहोस्।',  # Please enter date
            'invalid': 'मान्य विक्रम संवत मिति प्रविष्ट गर्नुहोस्।'  # Enter valid BS date
        }
    )
```

## BSDateTimeFormField

Form field for Bikram Sambat datetimes.

### Basic Usage

```python
from bikram_sambat_fields import BSDateTimeFormField

class ArticleForm(forms.Form):
    title = forms.CharField(max_length=200)
    publish_at = BSDateTimeFormField()
```

### Field Options

```python
import bikram_sambat

class ArticleForm(forms.Form):
    # Required datetime
    publish_at = BSDateTimeFormField(required=True)
    
    # Optional datetime
    expire_at = BSDateTimeFormField(required=False)
    
    # With default value
    created_at = BSDateTimeFormField(
        initial=bikram_sambat.datetime.now()
    )
```

### Accepted Formats

The field accepts multiple datetime formats:

```python
# ISO format with T separator
form = ArticleForm(data={'publish_at': '2080-07-10T14:30:00'})  # ✅

# Space-separated format
form = ArticleForm(data={'publish_at': '2080-07-10 14:30:00'})  # ✅

# bikram_sambat.datetime object
import bikram_sambat
form = ArticleForm(data={
    'publish_at': bikram_sambat.datetime(2080, 7, 10, 14, 30, 0)
})  # ✅
```

## ModelForm Integration

BS form fields work seamlessly with Django ModelForms.

### Automatic Field Generation

```python
from django.db import models
from bikram_sambat_fields import BSDateField, BSDateTimeField

class Event(models.Model):
    name = models.CharField(max_length=200)
    event_date = BSDateField()
    created_at = BSDateTimeField(auto_now_add=True)

from django import forms

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'event_date']
        # BS form fields are automatically used!
```

### Customizing ModelForm

```python
class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'event_date']
        labels = {
            'event_date': 'कार्यक्रमको मिति'  # Event Date in Nepali
        }
        help_texts = {
            'event_date': 'विक्रम संवत मितिमा प्रविष्ट गर्नुहोस्'
        }
        widgets = {
            'event_date': forms.DateInput(attrs={
                'class': 'form-control',
                'placeholder': 'YYYY-MM-DD'
            })
        }
```

## Custom Widgets

BS fields use `BSDateInput` and `BSDateTimeInput` widgets by default, which add helpful placeholders.

### Using Custom Widget

```python
from django import forms
from bikram_sambat_fields import BSDateFormField

class EventForm(forms.Form):
    event_date = BSDateFormField(
        widget=forms.DateInput(attrs={
            'class': 'datepicker',
            'placeholder': 'विक्रम संवत मिति',
            'data-bs-format': 'true'
        })
    )
```

### JavaScript Integration

```html
<!-- In your template -->
<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Submit</button>
</form>

<script>
// Example: Initialize a BS date picker
document.querySelector('.datepicker').addEventListener('focus', function() {
    // Initialize your BS date picker library
    // e.g., nepali-datepicker, bs-datepicker, etc.
});
</script>
```

## Examples

### Event Registration Form

```python
from django import forms
from bikram_sambat_fields import BSDateFormField, BSDateTimeFormField
import bikram_sambat

class EventRegistrationForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        label="Full Name"
    )
    email = forms.EmailField()
    event_date = BSDateFormField(
        label="Preferred Event Date",
        help_text="Select your preferred date for the event"
    )
    arrival_time = BSDateTimeFormField(
        label="Expected Arrival Time",
        required=False
    )
    
    def clean_event_date(self):
        """Ensure event date is in the future."""
        date = self.cleaned_data['event_date']
        today = bikram_sambat.date.today()
        
        if date < today:
            raise forms.ValidationError(
                "Event date must be in the future."
            )
        
        return date
    
    def clean(self):
        """Cross-field validation."""
        cleaned_data = super().clean()
        event_date = cleaned_data.get('event_date')
        arrival_time = cleaned_data.get('arrival_time')
        
        if arrival_time and event_date:
            if arrival_time.date() != event_date:
                raise forms.ValidationError(
                    "Arrival time must be on the event date."
                )
        
        return cleaned_data

# Usage in view
def register_event(request):
    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)
        if form.is_valid():
            # Process registration
            name = form.cleaned_data['name']
            event_date = form.cleaned_data['event_date']
            print(f"Registered {name} for {event_date}")
            return redirect('success')
    else:
        form = EventRegistrationForm()
    
    return render(request, 'register.html', {'form': form})
```

### Date Range Form

```python
from django import forms
from bikram_sambat_fields import BSDateFormField
import bikram_sambat

class DateRangeForm(forms.Form):
    start_date = BSDateFormField(label="Start Date")
    end_date = BSDateFormField(label="End Date")
    
    def clean(self):
        """Ensure end date is after start date."""
        cleaned_data = super().clean()
        start = cleaned_data.get('start_date')
        end = cleaned_data.get('end_date')
        
        if start and end:
            if end < start:
                raise forms.ValidationError(
                    "End date must be after start date."
                )
            
            # Optionally limit range duration
            days_diff = (end.togregorian() - start.togregorian()).days
            if days_diff > 365:
                raise forms.ValidationError(
                    "Date range cannot exceed 1 year."
                )
        
        return cleaned_data

# Usage
form = DateRangeForm(data={
    'start_date': '2080-01-01',
    'end_date': '2080-12-30'
})

if form.is_valid():
    start = form.cleaned_data['start_date']
    end = form.cleaned_data['end_date']
    # Query data in this range
    from myapp.models import Event
    events = Event.objects.filter(date__range=[start, end])
```

### Fiscal Year Selection Form

```python
from django import forms
from bikram_sambat_fields import BSDateFormField, fiscal
import bikram_sambat

class FiscalYearForm(forms.Form):
    QUARTER_CHOICES = [
        (1, 'Q1 (Shrawan-Ashwin)'),
        (2, 'Q2 (Kartik-Poush)'),
        (3, 'Q3 (Magh-Chaitra)'),
        (4, 'Q4 (Baisakh-Ashad)'),
    ]
    
    fiscal_year = forms.IntegerField(
        label="Fiscal Year",
        min_value=2070,
        max_value=2100,
        initial=fiscal.get_fiscal_year()
    )
    quarter = forms.ChoiceField(
        label="Quarter",
        choices=QUARTER_CHOICES,
        required=False
    )
    
    def get_date_range(self):
        """Get start and end dates based on selection."""
        fy = self.cleaned_data['fiscal_year']
        quarter = self.cleaned_data.get('quarter')
        
        if quarter:
            quarter = int(quarter)
            start = fiscal.get_quarter_start(fy, quarter, as_ad=True)
            end = fiscal.get_quarter_end(fy, quarter, as_ad=True)
        else:
            start = fiscal.get_fiscal_year_start(fy, as_ad=True)
            end = fiscal.get_fiscal_year_end(fy, as_ad=True)
        
        return start, end

# Usage in view
def fiscal_report(request):
    if request.method == 'POST':
        form = FiscalYearForm(request.POST)
        if form.is_valid():
            start, end = form.get_date_range()
            # Generate report for this period
            from myapp.models import Transaction
            transactions = Transaction.objects.filter(
                date__range=[start, end]
            )
            return render(request, 'report.html', {
                'transactions': transactions,
                'start': start,
                'end': end
            })
    else:
        form = FiscalYearForm()
    
    return render(request, 'fiscal_form.html', {'form': form})
```

### Multi-Date Formset

```python
from django import forms
from django.forms import formset_factory
from bikram_sambat_fields import BSDateFormField

class HolidayForm(forms.Form):
    name = forms.CharField(max_length=100)
    date = BSDateFormField()

# Create formset
HolidayFormSet = formset_factory(HolidayForm, extra=3, can_delete=True)

# Usage in view
def manage_holidays(request):
    if request.method == 'POST':
        formset = HolidayFormSet(request.POST)
        if formset.is_valid():
            for form in formset:
                if form.cleaned_data and not form.cleaned_data.get('DELETE'):
                    name = form.cleaned_data['name']
                    date = form.cleaned_data['date']
                    # Save holiday
                    Holiday.objects.create(name=name, date=date)
            return redirect('success')
    else:
        formset = HolidayFormSet()
    
    return render(request, 'holidays.html', {'formset': formset})
```

## Tips and Best Practices

### 1. Provide Clear Labels in Nepali/English

```python
class EventForm(forms.Form):
    event_date = BSDateFormField(
        label="कार्यक्रमको मिति / Event Date",
        help_text="विक्रम संवत: YYYY-MM-DD"
    )
```

### 2. Use Placeholder Text

```python
from bikram_sambat_fields.widgets import BSDateInput

class EventForm(forms.Form):
    event_date = BSDateFormField(
        widget=BSDateInput(attrs={
            'placeholder': '२०८०-०७-१०'  # Nepali numerals
        })
    )
```

### 3. Validate Date Ranges

```python
def clean_end_date(self):
    start = self.cleaned_data.get('start_date')
    end = self.cleaned_data['end_date']
    
    if start and end < start:
        raise forms.ValidationError("End date must be after start date")
    
    return end
```

### 4. Provide Initial Values

```python
import bikram_sambat

class EventForm(forms.Form):
    event_date = BSDateFormField(
        initial=bikram_sambat.date.today()  # Default to today
    )
```

## Next Steps

- Learn about [Serializer Fields](serializer-fields.md) for DRF
- Explore [Fiscal Year Utilities](fiscal-year.md)
- Check out [Advanced Examples](examples.md)
