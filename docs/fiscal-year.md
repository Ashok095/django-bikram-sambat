# Fiscal Year Utilities Guide

This guide covers the fiscal year utilities for working with Nepali fiscal years and quarters in Bikram Sambat calendar.

## Table of Contents

- [Introduction](#introduction)
- [Configuration](#configuration)
- [Fiscal Year Functions](#fiscal-year-functions)
- [Quarter Functions](#quarter-functions)
- [Date Checking Functions](#date-checking-functions)
- [Examples](#examples)

## Introduction

Nepal's fiscal year starts on **Shrawan 1** (month 4, day 1) and ends on **Ashad 32/31** (month 3, last day) of the next BS year.

For example, Fiscal Year 2080/81:
- **Starts**: Shrawan 1, 2080 (2080-04-01)
- **Ends**: Ashad 32, 2081 (2081-03-32)

The fiscal year is divided into 4 quarters:
- **Q1**: Shrawan-Ashwin (months 4-6)
- **Q2**: Kartik-Poush (months 7-9)
- **Q3**: Magh-Chaitra (months 10-12)
- **Q4**: Baisakh-Ashadh (months 1-3, next year)

## Configuration

Customize fiscal year start in your Django settings:

```python
# settings.py

# Default is Shrawan 1 (month 4, day 1)
BS_FISCAL_YEAR_START_MONTH = 4  # Shrawan
BS_FISCAL_YEAR_START_DAY = 1

# If your organization uses a different fiscal year start:
# BS_FISCAL_YEAR_START_MONTH = 1  # Baisakh
# BS_FISCAL_YEAR_START_DAY = 1
```

## Fiscal Year Functions

### get_fiscal_year()

Get the fiscal year for a given date.

**Signature:**
```python
fiscal.get_fiscal_year(date=None) -> int
```

**Parameters:**
- `date`: BS date, AD date, BS datetime, or AD datetime. If `None`, uses current date.

**Returns:**
- Integer representing the fiscal year (the BS year when the fiscal year starts)

**Examples:**
```python
from bikram_sambat_fields import fiscal
import bikram_sambat
import datetime

# Get fiscal year for a BS date
date = bikram_sambat.date(2080, 8, 15)  # Kartik 15, 2080
fy = fiscal.get_fiscal_year(date)
print(fy)  # 2080 (Fiscal Year 2080/81)

# Get fiscal year for a date before Shrawan 1
date = bikram_sambat.date(2080, 2, 15)  # Jestha 15, 2080
fy = fiscal.get_fiscal_year(date)
print(fy)  # 2079 (Fiscal Year 2079/80)

# Get fiscal year from AD date
ad_date = datetime.date(2023, 10, 15)
fy = fiscal.get_fiscal_year(ad_date)
print(fy)  # 2080

# Get current fiscal year
current_fy = fiscal.get_fiscal_year()
print(current_fy)  # e.g., 2082
```

**Logic:**
- If date is before Shrawan 1 of that BS year, it belongs to the previous fiscal year
- If date is on or after Shrawan 1, it belongs to the current fiscal year

### get_fiscal_year_start()

Get the start date of a fiscal year.

**Signature:**
```python
fiscal.get_fiscal_year_start(fiscal_year=None, as_ad=False) -> Union[bikram_sambat.date, datetime.date]
```

**Parameters:**
- `fiscal_year`: Integer fiscal year. If `None`, uses current fiscal year.
- `as_ad`: If `True`, returns Gregorian date. If `False` (default), returns BS date.

**Returns:**
- `bikram_sambat.date` if `as_ad=False`
- `datetime.date` if `as_ad=True`

**Examples:**
```python
from bikram_sambat_fields import fiscal

# Get start of FY 2080/81 in BS
start = fiscal.get_fiscal_year_start(2080)
print(start)  # 2080-04-01 (Shrawan 1, 2080)
print(type(start))  # <class 'bikram_sambat.bs_date.BSDate'>

# Get start in AD (Gregorian)
start_ad = fiscal.get_fiscal_year_start(2080, as_ad=True)
print(start_ad)  # 2023-07-17 (approximate)
print(type(start_ad))  # <class 'datetime.date'>

# Get current fiscal year start
current_start = fiscal.get_fiscal_year_start()
print(current_start)  # Start of current FY
```

### get_fiscal_year_end()

Get the end date of a fiscal year (last day before next FY starts).

**Signature:**
```python
fiscal.get_fiscal_year_end(fiscal_year=None, as_ad=False) -> Union[bikram_sambat.date, datetime.date]
```

**Parameters:**
- `fiscal_year`: Integer fiscal year. If `None`, uses current fiscal year.
- `as_ad`: If `True`, returns Gregorian date. If `False` (default), returns BS date.

**Returns:**
- `bikram_sambat.date` if `as_ad=False`
- `datetime.date` if `as_ad=True`

**Examples:**
```python
from bikram_sambat_fields import fiscal

# Get end of FY 2080/81 in BS
end = fiscal.get_fiscal_year_end(2080)
print(end)  # 2081-03-32 (Ashad 32, 2081)

# Get end in AD
end_ad = fiscal.get_fiscal_year_end(2080, as_ad=True)
print(end_ad)  # 2024-07-16 (approximate)

# Verify fiscal year span
start = fiscal.get_fiscal_year_start(2080)
end = fiscal.get_fiscal_year_end(2080)
days = (end.togregorian() - start.togregorian()).days
print(f"Fiscal year spans {days} days")  # ~365 days
```

## Quarter Functions

### get_quarter_start()

Get the start date of a fiscal quarter.

**Signature:**
```python
fiscal.get_quarter_start(fiscal_year=None, quarter=1, as_ad=False) -> Union[bikram_sambat.date, datetime.date]
```

**Parameters:**
- `fiscal_year`: Integer fiscal year. If `None`, uses current fiscal year.
- `quarter`: Quarter number (1, 2, 3, or 4)
- `as_ad`: If `True`, returns Gregorian date.

**Returns:**
- Start date of the specified quarter

**Examples:**
```python
from bikram_sambat_fields import fiscal

# Q1 starts with fiscal year (Shrawan 1)
q1 = fiscal.get_quarter_start(2080, 1)
print(q1)  # 2080-04-01 (Shrawan 1, 2080)

# Q2 starts 3 months later (Kartik 1)
q2 = fiscal.get_quarter_start(2080, 2)
print(q2)  # 2080-07-01 (Kartik 1, 2080)

# Q3 starts 6 months after FY start (Magh 1)
q3 = fiscal.get_quarter_start(2080, 3)
print(q3)  # 2080-10-01 (Magh 1, 2080)

# Q4 starts 9 months after FY start, wraps to next year (Baisakh 1)
q4 = fiscal.get_quarter_start(2080, 4)
print(q4)  # 2081-01-01 (Baisakh 1, 2081)

# Get as AD date
q1_ad = fiscal.get_quarter_start(2080, 1, as_ad=True)
print(q1_ad)  # datetime.date object
```

### get_quarter_end()

Get the end date of a fiscal quarter.

**Signature:**
```python
fiscal.get_quarter_end(fiscal_year=None, quarter=1, as_ad=False) -> Union[bikram_sambat.date, datetime.date]
```

**Parameters:**
- `fiscal_year`: Integer fiscal year. If `None`, uses current fiscal year.
- `quarter`: Quarter number (1, 2, 3, or 4)
- `as_ad`: If `True`, returns Gregorian date.

**Returns:**
- End date of the specified quarter (day before next quarter starts)

**Examples:**
```python
from bikram_sambat_fields import fiscal

# Q1 ends the day before Q2 starts
q1_end = fiscal.get_quarter_end(2080, 1)
print(q1_end)  # 2080-06-32 (Ashwin 32, 2080)

# Q4 ends the day before next fiscal year starts
q4_end = fiscal.get_quarter_end(2080, 4)
print(q4_end)  # 2081-03-32 (Ashad 32, 2081)

# Verify quarter spans ~90 days
q1_start = fiscal.get_quarter_start(2080, 1)
q1_end = fiscal.get_quarter_end(2080, 1)
days = (q1_end.togregorian() - q1_start.togregorian()).days
print(f"Q1 spans {days} days")  # ~90 days
```

### get_current_quarter()

Get the current fiscal year and quarter.

**Signature:**
```python
fiscal.get_current_quarter() -> Tuple[int, int]
```

**Returns:**
- Tuple of `(fiscal_year, quarter)`

**Examples:**
```python
from bikram_sambat_fields import fiscal

# Get current FY and quarter
fy, quarter = fiscal.get_current_quarter()
print(f"Current: FY {fy}/{fy+1}, Q{quarter}")
# Output: Current: FY 2082/2083, Q3

# Use it to filter current quarter data
from myapp.models import Sale
current_fy, current_q = fiscal.get_current_quarter()
q_start = fiscal.get_quarter_start(current_fy, current_q, as_ad=True)
q_end = fiscal.get_quarter_end(current_fy, current_q, as_ad=True)
current_sales = Sale.objects.filter(date__range=[q_start, q_end])
```

## Date Checking Functions

### is_in_fiscal_year()

Check if a date falls within a specific fiscal year.

**Signature:**
```python
fiscal.is_in_fiscal_year(date, fiscal_year) -> bool
```

**Parameters:**
- `date`: BS or AD date to check
- `fiscal_year`: Integer fiscal year

**Returns:**
- `True` if date is in the fiscal year, `False` otherwise

**Examples:**
```python
from bikram_sambat_fields import fiscal
import bikram_sambat

# Check if date is in FY 2080/81
date = bikram_sambat.date(2080, 8, 15)  # Kartik 15, 2080
result = fiscal.is_in_fiscal_year(date, 2080)
print(result)  # True

# Date before fiscal year start
date = bikram_sambat.date(2080, 2, 15)  # Jestha 15, 2080
result = fiscal.is_in_fiscal_year(date, 2080)
print(result)  # False (it's in FY 2079/80)

# Works with AD dates too
import datetime
ad_date = datetime.date(2023, 10, 15)
result = fiscal.is_in_fiscal_year(ad_date, 2080)
print(result)  # True
```

### is_in_quarter()

Check if a date falls within a specific quarter of a fiscal year.

**Signature:**
```python
fiscal.is_in_quarter(date, fiscal_year, quarter) -> bool
```

**Parameters:**
- `date`: BS or AD date to check
- `fiscal_year`: Integer fiscal year
- `quarter`: Quarter number (1, 2, 3, or 4)

**Returns:**
- `True` if date is in the specified quarter, `False` otherwise

**Examples:**
```python
from bikram_sambat_fields import fiscal
import bikram_sambat

# Check if date is in Q1 of FY 2080/81
date = bikram_sambat.date(2080, 5, 15)  # Bhadra 15, 2080
result = fiscal.is_in_quarter(date, 2080, 1)
print(result)  # True (Q1 is Shrawan-Ashwin)

# Check if in Q2
result = fiscal.is_in_quarter(date, 2080, 2)
print(result)  # False

# Check date in Q4 (which wraps to next year)
date = bikram_sambat.date(2081, 2, 15)  # Jestha 15, 2081
result = fiscal.is_in_quarter(date, 2080, 4)
print(result)  # True (Q4 is Baisakh-Ashad of next year)
```

## Examples

### Financial Reporting

```python
from bikram_sambat_fields import fiscal
from myapp.models import Transaction

def get_quarterly_report(fiscal_year, quarter):
    """Get financial report for a specific quarter."""
    q_start = fiscal.get_quarter_start(fiscal_year, quarter, as_ad=True)
    q_end = fiscal.get_quarter_end(fiscal_year, quarter, as_ad=True)
    
    transactions = Transaction.objects.filter(
        date__range=[q_start, q_end]
    )
    
    total = sum(t.amount for t in transactions)
    
    return {
        'fiscal_year': f"{fiscal_year}/{fiscal_year + 1}",
        'quarter': f"Q{quarter}",
        'period': f"{q_start} to {q_end}",
        'transactions': transactions.count(),
        'total': total
    }

# Generate report for Q2 of FY 2080/81
report = get_quarterly_report(2080, 2)
print(f"FY {report['fiscal_year']}, {report['quarter']}")
print(f"Period: {report['period']}")
print(f"Transactions: {report['transactions']}")
print(f"Total: Rs. {report['total']:,.2f}")
```

### Year-to-Date Analysis

```python
from bikram_sambat_fields import fiscal
from myapp.models import Sale
import bikram_sambat

def get_ytd_sales():
    """Get year-to-date sales for current fiscal year."""
    current_fy = fiscal.get_fiscal_year()
    fy_start = fiscal.get_fiscal_year_start(current_fy, as_ad=True)
    today = bikram_sambat.date.today().togregorian()
    
    ytd_sales = Sale.objects.filter(
        date__range=[fy_start, today]
    )
    
    return {
        'fiscal_year': f"{current_fy}/{current_fy + 1}",
        'start_date': fy_start,
        'end_date': today,
        'sales_count': ytd_sales.count(),
        'total_amount': sum(s.amount for s in ytd_sales)
    }

# Get YTD sales
ytd = get_ytd_sales()
print(f"YTD Sales for FY {ytd['fiscal_year']}")
print(f"Count: {ytd['sales_count']}")
print(f"Amount: Rs. {ytd['total_amount']:,.2f}")
```

### Quarterly Comparison

```python
from bikram_sambat_fields import fiscal
from myapp.models import Revenue
from django.db.models import Sum

def compare_quarters(fiscal_year):
    """Compare all quarters of a fiscal year."""
    results = []
    
    for quarter in range(1, 5):
        q_start = fiscal.get_quarter_start(fiscal_year, quarter, as_ad=True)
        q_end = fiscal.get_quarter_end(fiscal_year, quarter, as_ad=True)
        
        total = Revenue.objects.filter(
            date__range=[q_start, q_end]
        ).aggregate(total=Sum('amount'))['total'] or 0
        
        results.append({
            'quarter': quarter,
            'total': total
        })
    
    return results

# Compare FY 2080/81 quarters
comparison = compare_quarters(2080)
for q in comparison:
    print(f"Q{q['quarter']}: Rs. {q['total']:,.2f}")

# Find best quarter
best_q = max(comparison, key=lambda x: x['total'])
print(f"\nBest Quarter: Q{best_q['quarter']} (Rs. {best_q['total']:,.2f})")
```

### Budget Tracking

```python
from bikram_sambat_fields import fiscal
from myapp.models import Budget, Expense
import bikram_sambat

class BudgetTracker:
    def __init__(self, fiscal_year, quarter):
        self.fiscal_year = fiscal_year
        self.quarter = quarter
        self.q_start = fiscal.get_quarter_start(fiscal_year, quarter, as_ad=True)
        self.q_end = fiscal.get_quarter_end(fiscal_year, quarter, as_ad=True)
    
    def get_budget(self, category):
        """Get budget for a category."""
        return Budget.objects.filter(
            fiscal_year=self.fiscal_year,
            quarter=self.quarter,
            category=category
        ).first()
    
    def get_spent(self, category):
        """Get amount spent in this quarter."""
        expenses = Expense.objects.filter(
            category=category,
            date__range=[self.q_start, self.q_end]
        )
        return sum(e.amount for e in expenses)
    
    def get_remaining(self, category):
        """Get remaining budget."""
        budget = self.get_budget(category)
        if not budget:
            return 0
        spent = self.get_spent(category)
        return budget.amount - spent
    
    def is_over_budget(self, category):
        """Check if over budget."""
        return self.get_remaining(category) < 0

# Track budget for Q2 of FY 2080/81
tracker = BudgetTracker(2080, 2)

categories = ['Marketing', 'Operations', 'Salaries']
for cat in categories:
    spent = tracker.get_spent(cat)
    remaining = tracker.get_remaining(cat)
    status = "⚠️ Over Budget" if tracker.is_over_budget(cat) else "✅ On Track"
    
    print(f"{cat}:")
    print(f"  Spent: Rs. {spent:,.2f}")
    print(f"  Remaining: Rs. {remaining:,.2f}")
    print(f"  Status: {status}\n")
```

### Fiscal Year Calendar View

```python
from bikram_sambat_fields import fiscal
from myapp.models import Event
import bikram_sambat

def get_fiscal_calendar(fiscal_year):
    """Get events organized by quarter for a fiscal year."""
    calendar = {}
    
    for quarter in range(1, 5):
        q_start = fiscal.get_quarter_start(fiscal_year, quarter, as_ad=True)
        q_end = fiscal.get_quarter_end(fiscal_year, quarter, as_ad=True)
        
        events = Event.objects.filter(
            date__range=[q_start, q_end]
        ).order_by('date')
        
        calendar[f"Q{quarter}"] = {
            'start': fiscal.get_quarter_start(fiscal_year, quarter),
            'end': fiscal.get_quarter_end(fiscal_year, quarter),
            'events': list(events)
        }
    
    return calendar

# Get calendar for FY 2080/81
calendar = get_fiscal_calendar(2080)

for quarter, data in calendar.items():
    print(f"\n{quarter} ({data['start']} to {data['end']})")
    print("=" * 50)
    if data['events']:
        for event in data['events']:
            print(f"  - {event.date}: {event.title}")
    else:
        print("  No events")
```

### Automatic FY/Quarter Detection

```python
from bikram_sambat_fields import fiscal
from myapp.models import Transaction
import bikram_sambat

class TransactionManager:
    @staticmethod
    def create_transaction(amount, description):
        """Create transaction and automatically set FY and quarter."""
        date = bikram_sambat.date.today()
        fy = fiscal.get_fiscal_year(date)
        
        # Determine quarter
        for q in range(1, 5):
            if fiscal.is_in_quarter(date, fy, q):
                quarter = q
                break
        
        return Transaction.objects.create(
            date=date,
            amount=amount,
            description=description,
            fiscal_year=fy,
            quarter=quarter
        )
    
    @staticmethod
    def get_current_quarter_transactions():
        """Get all transactions from current quarter."""
        fy, quarter = fiscal.get_current_quarter()
        return Transaction.objects.filter(
            fiscal_year=fy,
            quarter=quarter
        )

# Create transaction (FY and quarter auto-detected)
txn = TransactionManager.create_transaction(
    amount=50000,
    description="Office supplies"
)
print(f"Created in FY {txn.fiscal_year}/{txn.fiscal_year+1}, Q{txn.quarter}")

# Get current quarter transactions
current = TransactionManager.get_current_quarter_transactions()
print(f"Current quarter has {current.count()} transactions")
```

## Tips and Best Practices

### 1. Use `as_ad=True` for Database Queries

When filtering Django models, convert to AD dates for better performance:

```python
# ✅ Good: Convert to AD for database queries
q_start = fiscal.get_quarter_start(2080, 1, as_ad=True)
q_end = fiscal.get_quarter_end(2080, 1, as_ad=True)
results = MyModel.objects.filter(date__range=[q_start, q_end])

# ❌ Avoid: Using BS dates in queries (less efficient)
q_start_bs = fiscal.get_quarter_start(2080, 1)
results = MyModel.objects.filter(date=q_start_bs)  # Converted on every comparison
```

### 2. Cache Fiscal Year Calculations

If you're doing many FY calculations, cache the results:

```python
from django.core.cache import cache

def get_cached_fy_bounds(fiscal_year):
    """Get fiscal year bounds with caching."""
    cache_key = f"fy_bounds_{fiscal_year}"
    bounds = cache.get(cache_key)
    
    if not bounds:
        bounds = {
            'start': fiscal.get_fiscal_year_start(fiscal_year, as_ad=True),
            'end': fiscal.get_fiscal_year_end(fiscal_year, as_ad=True)
        }
        cache.set(cache_key, bounds, timeout=86400)  # Cache for 1 day
    
    return bounds
```

### 3. Validate Quarter Input

Always validate quarter numbers:

```python
def process_quarter(fiscal_year, quarter):
    if quarter not in [1, 2, 3, 4]:
        raise ValueError(f"Invalid quarter: {quarter}. Must be 1, 2, 3, or 4.")
    
    # Process...
```

### 4. Handle Year Wrap for Q4

Remember that Q4 wraps to the next BS year:

```python
# Q4 of FY 2080/81 is in BS year 2081
q4_start = fiscal.get_quarter_start(2080, 4)
print(q4_start)  # 2081-01-01 (note: year is 2081)
```

## Next Steps

- Learn about [Model Fields](model-fields.md)
- Explore [Advanced Examples](examples.md)
- Check out [API Reference](api-reference.md)
