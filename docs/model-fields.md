# Model Fields Guide

This guide covers using Bikram Sambat date and datetime fields in your Django models.

## Table of Contents

- [BSDateField](#bsdatefield)
- [BSDateTimeField](#bsdatetimefield)
- [Field Options](#field-options)
- [Querying](#querying)
- [Examples](#examples)

## BSDateField

A Django model field that stores Bikram Sambat dates. Internally stores as Gregorian (AD) dates in the database, but presents as BS dates in Python.

### Basic Usage

```python
from django.db import models
from bikram_sambat_fields import BSDateField

class Event(models.Model):
    name = models.CharField(max_length=200)
    date = BSDateField()
```

### Creating Objects

```python
import bikram_sambat

# Method 1: Using bikram_sambat.date object
event = Event.objects.create(
    name="Dashain",
    date=bikram_sambat.date(2080, 7, 10)  # Kartik 10, 2080
)

# Method 2: Using string (YYYY-MM-DD format)
event = Event.objects.create(
    name="New Year",
    date="2081-01-01"  # Baisakh 1, 2081
)

# Method 3: Using Gregorian date (will be converted to BS)
import datetime
event = Event.objects.create(
    name="Event",
    date=datetime.date(2023, 4, 14)  # Will be converted to BS
)
```

### Accessing Values

```python
event = Event.objects.first()
print(event.date)  # 2080-07-10
print(type(event.date))  # <class 'bikram_sambat.bs_date.BSDate'>

# Access components
print(event.date.year)   # 2080
print(event.date.month)  # 7 (Kartik)
print(event.date.day)    # 10

# Convert to Gregorian
ad_date = event.date.togregorian()
print(ad_date)  # 2023-10-26 (approx)
```

## BSDateTimeField

A Django model field that stores Bikram Sambat datetimes.

### Basic Usage

```python
from django.db import models
from bikram_sambat_fields import BSDateTimeField

class Article(models.Model):
    title = models.CharField(max_length=200)
    published_at = BSDateTimeField()
    created_at = BSDateTimeField(auto_now_add=True)
    updated_at = BSDateTimeField(auto_now=True)
```

### Creating Objects

```python
import bikram_sambat

# Method 1: Using bikram_sambat.datetime object
article = Article.objects.create(
    title="My Article",
    published_at=bikram_sambat.datetime(2080, 7, 10, 14, 30, 0)
)

# Method 2: Using string
article = Article.objects.create(
    title="Another Article",
    published_at="2080-07-10T14:30:00"  # ISO format
)

# Method 3: Space-separated format
article = Article.objects.create(
    title="Third Article",
    published_at="2080-07-10 14:30:00"
)
```

### Accessing Values

```python
article = Article.objects.first()
print(article.published_at)  # 2080-07-10T14:30:00

# Access components
print(article.published_at.year)    # 2080
print(article.published_at.month)   # 7
print(article.published_at.day)     # 10
print(article.published_at.hour)    # 14
print(article.published_at.minute)  # 30
print(article.published_at.second)  # 0

# Convert to Gregorian
ad_datetime = article.published_at.togregorian()
```

## Field Options

Both `BSDateField` and `BSDateTimeField` support all standard Django field options:

### null and blank

```python
class Event(models.Model):
    date = BSDateField(null=True, blank=True)  # Optional field
    name = models.CharField(max_length=200)
```

### default

```python
import bikram_sambat

class Event(models.Model):
    date = BSDateField(default=bikram_sambat.date.today)
    name = models.CharField(max_length=200)
```

### auto_now and auto_now_add

```python
class Article(models.Model):
    title = models.CharField(max_length=200)
    created_at = BSDateTimeField(auto_now_add=True)  # Set on creation
    updated_at = BSDateTimeField(auto_now=True)      # Set on every save
```

**Note:** When using `auto_now` or `auto_now_add`, the model instance will have a BS datetime object (not AD) after saving:

```python
article = Article.objects.create(title="Test")
print(type(article.created_at))  # <class 'bikram_sambat.bs_datetime.BSDateTime'>
print(article.created_at)         # 2082-11-15T14:30:45 (current BS datetime)
```

### db_index

```python
class Event(models.Model):
    date = BSDateField(db_index=True)  # Create database index
    name = models.CharField(max_length=200)
```

### help_text and verbose_name

```python
class Event(models.Model):
    date = BSDateField(
        verbose_name="Event Date (Bikram Sambat)",
        help_text="Enter date in BS format (YYYY-MM-DD)"
    )
```

## Querying

BS date fields support all standard Django query operations.

### Exact Lookups

```python
import bikram_sambat

# Find events on specific date
events = Event.objects.filter(date=bikram_sambat.date(2080, 7, 10))

# Using string
events = Event.objects.filter(date="2080-07-10")
```

### Comparison Lookups

```python
# Greater than
future_events = Event.objects.filter(
    date__gt=bikram_sambat.date(2080, 1, 1)
)

# Less than
past_events = Event.objects.filter(
    date__lt=bikram_sambat.date.today()
)

# Greater than or equal
events = Event.objects.filter(
    date__gte="2080-01-01"
)

# Less than or equal
events = Event.objects.filter(
    date__lte="2080-12-30"
)
```

### Range Lookups

```python
# Events between two dates
events = Event.objects.filter(
    date__range=[
        bikram_sambat.date(2080, 1, 1),
        bikram_sambat.date(2080, 12, 30)
    ]
)

# Events in a month
events = Event.objects.filter(
    date__range=[
        bikram_sambat.date(2080, 7, 1),
        bikram_sambat.date(2080, 7, 32)  # Last day of Kartik
    ]
)
```

### Custom BS Year Lookup

Query by Bikram Sambat year:

```python
# All events in BS year 2080
events = Event.objects.filter(date__bs_year=2080)

# Combine with other filters
kartik_2080 = Event.objects.filter(
    date__bs_year=2080
).filter(
    date__gte="2080-07-01",
    date__lte="2080-07-32"
)
```

### Ordering

```python
# Ascending order
events = Event.objects.all().order_by('date')

# Descending order
events = Event.objects.all().order_by('-date')

# Multiple fields
events = Event.objects.all().order_by('date', 'name')
```

### Aggregation

```python
from django.db.models import Count, Min, Max

# Count events by year
from django.db.models.functions import ExtractYear
event_counts = Event.objects.annotate(
    year=ExtractYear('date')
).values('year').annotate(count=Count('id'))

# Get date range
stats = Event.objects.aggregate(
    earliest=Min('date'),
    latest=Max('date')
)
print(stats['earliest'])  # BS date object
print(stats['latest'])    # BS date object
```

## Examples

### Blog with BS Dates

```python
from django.db import models
from bikram_sambat_fields import BSDateField, BSDateTimeField

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    publish_date = BSDateField()
    created_at = BSDateTimeField(auto_now_add=True)
    updated_at = BSDateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-publish_date']
    
    def __str__(self):
        return f"{self.title} ({self.publish_date})"

# Usage
import bikram_sambat

# Create post for Dashain
post = Post.objects.create(
    title="Dashain Greetings",
    content="Happy Dashain 2080!",
    publish_date=bikram_sambat.date(2080, 7, 10)
)

# Get all posts from this year
current_year = bikram_sambat.date.today().year
this_year_posts = Post.objects.filter(publish_date__bs_year=current_year)

# Get recent posts
recent_posts = Post.objects.filter(
    publish_date__lte=bikram_sambat.date.today()
).order_by('-publish_date')[:10]
```

### Event Calendar

```python
from django.db import models
from bikram_sambat_fields import BSDateField, BSDateTimeField

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    start_date = BSDateField()
    end_date = BSDateField(null=True, blank=True)
    start_time = BSDateTimeField(null=True, blank=True)
    
    def is_multiday(self):
        return self.end_date and self.end_date > self.start_date
    
    def is_happening_on(self, date):
        """Check if event is happening on a given date."""
        if not self.end_date:
            return self.start_date == date
        return self.start_date <= date <= self.end_date

# Usage
import bikram_sambat

# Create Dashain festival (multi-day event)
dashain = Event.objects.create(
    title="Dashain Festival",
    description="10-day festival",
    start_date=bikram_sambat.date(2080, 7, 1),
    end_date=bikram_sambat.date(2080, 7, 10)
)

# Check if happening today
today = bikram_sambat.date.today()
if dashain.is_happening_on(today):
    print("Dashain is happening today!")

# Get all events happening in Kartik
kartik_events = Event.objects.filter(
    start_date__range=[
        bikram_sambat.date(2080, 7, 1),
        bikram_sambat.date(2080, 7, 32)
    ]
)
```

### School Management System

```python
class Student(models.Model):
    name = models.CharField(max_length=100)
    date_of_birth = BSDateField()
    enrollment_date = BSDateField(auto_now_add=True)
    
    @property
    def age_in_years(self):
        """Calculate age in BS years."""
        today = bikram_sambat.date.today()
        age = today.year - self.date_of_birth.year
        # Adjust if birthday hasn't occurred this year
        if (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day):
            age -= 1
        return age

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    score = models.DecimalField(max_digits=5, decimal_places=2)
    exam_date = BSDateField()
    
    class Meta:
        ordering = ['-exam_date']

# Usage
student = Student.objects.create(
    name="Ram Sharma",
    date_of_birth=bikram_sambat.date(2065, 1, 1)
)

print(f"Age: {student.age_in_years} years")

# Record exam grade
Grade.objects.create(
    student=student,
    subject="Mathematics",
    score=85.5,
    exam_date=bikram_sambat.date(2080, 10, 15)
)

# Get all exams in a fiscal year
from bikram_sambat_fields import fiscal
fy_start = fiscal.get_fiscal_year_start(2080, as_ad=True)
fy_end = fiscal.get_fiscal_year_end(2080, as_ad=True)
fy_exams = Grade.objects.filter(exam_date__range=[fy_start, fy_end])
```

## Tips and Best Practices

### 1. Use BS Dates Consistently

```python
# ✅ Good: Use BS dates in your application logic
today = bikram_sambat.date.today()
events = Event.objects.filter(date__gte=today)

# ❌ Avoid: Mixing AD and BS unnecessarily
import datetime
today_ad = datetime.date.today()  # Don't do this if you can use BS
```

### 2. Handle None Values

```python
event = Event.objects.filter(date__isnull=True).first()
if event and event.date:
    print(event.date)
```

### 3. Use Fiscal Year Utilities for FY Queries

```python
from bikram_sambat_fields import fiscal

# ✅ Good: Use fiscal utilities
fy_events = Event.objects.filter(
    date__range=[
        fiscal.get_fiscal_year_start(2080, as_ad=True),
        fiscal.get_fiscal_year_end(2080, as_ad=True)
    ]
)

# ❌ Avoid: Manual date calculations
fy_events = Event.objects.filter(
    date__gte="2080-04-01",
    date__lte="2081-03-32"  # Might get this wrong!
)
```

### 4. Index Frequently Queried Fields

```python
class Event(models.Model):
    date = BSDateField(db_index=True)  # Add index for better query performance
    name = models.CharField(max_length=200)
```

## Next Steps

- Learn about [Form Fields](form-fields.md)
- Explore [Fiscal Year Utilities](fiscal-year.md)
- Check out [Advanced Examples](examples.md)
