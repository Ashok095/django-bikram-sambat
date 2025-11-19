# Serializer Fields Guide (Django REST Framework)

This guide covers using Bikram Sambat date and datetime fields in Django REST Framework serializers.

## Quick Start

```python
from rest_framework import serializers
from bikram_sambat_fields import BSDateSerializerField, BSDateTimeSerializerField
from myapp.models import Event

class EventSerializer(serializers.ModelSerializer):
    event_date = BSDateSerializerField()
    created_at = BSDateTimeSerializerField(read_only=True)
    
    class Meta:
        model = Event
        fields = ['id', 'name', 'event_date', 'created_at']

# API Response
{
    "id": 1,
    "name": "Dashain 2080",
    "event_date": "2080-07-10",
    "created_at": "2082-11-15T14:30:45"
}
```

## BSDateSerializerField

Serializer field for Bikram Sambat dates.

### Basic Usage

```python
from rest_framework import serializers
from bikram_sambat_fields import BSDateSerializerField

class EventSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=200)
    date = BSDateSerializerField()
```

### Serialization (Output)

Converts `bikram_sambat.date` objects to strings:

```python
import bikram_sambat

# Model instance
event = Event(
    name="Dashain",
    date=bikram_sambat.date(2080, 7, 10)
)

# Serialized output
serializer = EventSerializer(event)
print(serializer.data)
# {'name': 'Dashain', 'date': '2080-07-10'}
```

### Deserialization (Input)

Converts strings to `bikram_sambat.date` objects:

```python
# API request data
data = {
    'name': 'New Year',
    'date': '2081-01-01'
}

serializer = EventSerializer(data=data)
if serializer.is_valid():
    validated_data = serializer.validated_data
    print(validated_data['date'])  # bikram_sambat.date(2081, 1, 1)
    print(type(validated_data['date']))  # <class 'bikram_sambat.bs_date.BSDate'>
```

### Field Options

```python
class EventSerializer(serializers.Serializer):
    # Required field
    date = BSDateSerializerField(required=True)
    
    # Optional field (can be null)
    end_date = BSDateSerializerField(required=False, allow_null=True)
    
    # Read-only field
    created_date = BSDateSerializerField(read_only=True)
    
    # Write-only field
    hidden_date = BSDateSerializerField(write_only=True)
    
    # With help text
    important_date = BSDateSerializerField(
        help_text="Enter date in BS format (YYYY-MM-DD)"
    )
```

## BSDateTimeSerializerField

Serializer field for Bikram Sambat datetimes.

### Basic Usage

```python
from bikram_sambat_fields import BSDateTimeSerializerField

class ArticleSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=200)
    published_at = BSDateTimeSerializerField()
```

### Serialization (Output)

Converts `bikram_sambat.datetime` objects to strings:

```python
import bikram_sambat

article = Article(
    title="My Article",
    published_at=bikram_sambat.datetime(2080, 7, 10, 14, 30, 45)
)

serializer = ArticleSerializer(article)
print(serializer.data)
# {'title': 'My Article', 'published_at': '2080-07-10T14:30:45'}
```

### Deserialization (Input)

Supports multiple datetime formats:

```python
# ISO format with T separator
data = {'title': 'Article', 'published_at': '2080-07-10T14:30:45'}
serializer = ArticleSerializer(data=data)
serializer.is_valid()  # True

# Space-separated format
data = {'title': 'Article', 'published_at': '2080-07-10 14:30:45'}
serializer = ArticleSerializer(data=data)
serializer.is_valid()  # True
```

## ModelSerializer Integration

BS serializer fields work seamlessly with ModelSerializer.

### Automatic Field Generation

```python
from django.db import models
from bikram_sambat_fields import BSDateField, BSDateTimeField

class Event(models.Model):
    name = models.CharField(max_length=200)
    event_date = BSDateField()
    created_at = BSDateTimeField(auto_now_add=True)

from rest_framework import serializers

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'
        # BS serializer fields are automatically used!
```

### Explicit Field Declaration

```python
from bikram_sambat_fields import BSDateSerializerField, BSDateTimeSerializerField

class EventSerializer(serializers.ModelSerializer):
    # Explicitly declare BS fields for more control
    event_date = BSDateSerializerField()
    created_at = BSDateTimeSerializerField(read_only=True)
    
    class Meta:
        model = Event
        fields = ['id', 'name', 'event_date', 'created_at']
```

## Validation

### Field-Level Validation

```python
import bikram_sambat
from rest_framework import serializers

class EventSerializer(serializers.ModelSerializer):
    event_date = BSDateSerializerField()
    
    def validate_event_date(self, value):
        """Ensure event date is in the future."""
        today = bikram_sambat.date.today()
        if value < today:
            raise serializers.ValidationError(
                "Event date must be in the future."
            )
        return value
    
    class Meta:
        model = Event
        fields = ['name', 'event_date']
```

### Object-Level Validation

```python
class DateRangeSerializer(serializers.Serializer):
    start_date = BSDateSerializerField()
    end_date = BSDateSerializerField()
    
    def validate(self, data):
        """Ensure end date is after start date."""
        if data['end_date'] < data['start_date']:
            raise serializers.ValidationError(
                "End date must be after start date."
            )
        return data
```

## Examples

### Complete CRUD API

```python
from rest_framework import viewsets, serializers
from bikram_sambat_fields import BSDateSerializerField, BSDateTimeSerializerField
from myapp.models import Event

class EventSerializer(serializers.ModelSerializer):
    event_date = BSDateSerializerField()
    created_at = BSDateTimeSerializerField(read_only=True)
    updated_at = BSDateTimeSerializerField(read_only=True)
    
    class Meta:
        model = Event
        fields = ['id', 'name', 'description', 'event_date', 
                  'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    
    def get_queryset(self):
        """Filter by date range if provided."""
        queryset = Event.objects.all()
        
        # Filter by date range
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')
        
        if start_date and end_date:
            queryset = queryset.filter(
                event_date__range=[start_date, end_date]
            )
        
        return queryset.order_by('event_date')

# urls.py
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register(r'events', EventViewSet)

# API Requests:
# GET /api/events/
# GET /api/events/1/
# POST /api/events/ {"name": "Dashain", "event_date": "2080-07-10"}
# PUT /api/events/1/ {"name": "Updated", "event_date": "2080-07-15"}
# DELETE /api/events/1/
# GET /api/events/?start_date=2080-01-01&end_date=2080-12-30
```

### Nested Serializers

```python
class TicketSerializer(serializers.ModelSerializer):
    purchase_date = BSDateSerializerField(read_only=True)
    
    class Meta:
        model = Ticket
        fields = ['id', 'ticket_number', 'price', 'purchase_date']

class EventSerializer(serializers.ModelSerializer):
    event_date = BSDateSerializerField()
    tickets = TicketSerializer(many=True, read_only=True)
    ticket_count = serializers.IntegerField(source='tickets.count', read_only=True)
    
    class Meta:
        model = Event
        fields = ['id', 'name', 'event_date', 'tickets', 'ticket_count']

# API Response
{
    "id": 1,
    "name": "Dashain Festival",
    "event_date": "2080-07-10",
    "ticket_count": 2,
    "tickets": [
        {"id": 1, "ticket_number": "T001", "price": "500.00", "purchase_date": "2080-06-15"},
        {"id": 2, "ticket_number": "T002", "price": "500.00", "purchase_date": "2080-06-20"}
    ]
}
```

### Custom Serializer Methods

```python
from bikram_sambat_fields import BSDateSerializerField, fiscal
import bikram_sambat

class TransactionSerializer(serializers.ModelSerializer):
    date = BSDateSerializerField()
    fiscal_year = serializers.SerializerMethodField()
    quarter = serializers.SerializerMethodField()
    days_ago = serializers.SerializerMethodField()
    
    class Meta:
        model = Transaction
        fields = ['id', 'amount', 'date', 'fiscal_year', 'quarter', 'days_ago']
    
    def get_fiscal_year(self, obj):
        """Get fiscal year for the transaction."""
        fy = fiscal.get_fiscal_year(obj.date)
        return f"{fy}/{fy + 1}"
    
    def get_quarter(self, obj):
        """Get quarter for the transaction."""
        fy, quarter = fiscal.get_current_quarter()
        if fiscal.is_in_fiscal_year(obj.date, fy):
            for q in range(1, 5):
                if fiscal.is_in_quarter(obj.date, fy, q):
                    return q
        return None
    
    def get_days_ago(self, obj):
        """Calculate days since transaction."""
        today = bikram_sambat.date.today()
        days = (today.togregorian() - obj.date.togregorian()).days
        return days

# API Response
{
    "id": 1,
    "amount": "50000.00",
    "date": "2080-08-15",
    "fiscal_year": "2080/2081",
    "quarter": 2,
    "days_ago": 127
}
```

### Fiscal Year Reporting API

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response
from bikram_sambat_fields import fiscal
from myapp.models import Sale
from django.db.models import Sum

@api_view(['GET'])
def fiscal_year_report(request, fiscal_year):
    """Get quarterly sales report for a fiscal year."""
    quarters = []
    
    for quarter in range(1, 5):
        q_start = fiscal.get_quarter_start(fiscal_year, quarter, as_ad=True)
        q_end = fiscal.get_quarter_end(fiscal_year, quarter, as_ad=True)
        
        sales = Sale.objects.filter(date__range=[q_start, q_end])
        total = sales.aggregate(total=Sum('amount'))['total'] or 0
        
        quarters.append({
            'quarter': quarter,
            'start_date': str(fiscal.get_quarter_start(fiscal_year, quarter)),
            'end_date': str(fiscal.get_quarter_end(fiscal_year, quarter)),
            'sales_count': sales.count(),
            'total_amount': float(total)
        })
    
    return Response({
        'fiscal_year': f"{fiscal_year}/{fiscal_year + 1}",
        'quarters': quarters,
        'total_sales': sum(q['sales_count'] for q in quarters),
        'total_amount': sum(q['total_amount'] for q in quarters)
    })

# GET /api/reports/fiscal-year/2080/
# Response:
{
    "fiscal_year": "2080/2081",
    "quarters": [
        {
            "quarter": 1,
            "start_date": "2080-04-01",
            "end_date": "2080-06-32",
            "sales_count": 45,
            "total_amount": 125000.0
        },
        ...
    ],
    "total_sales": 180,
    "total_amount": 450000.0
}
```

### Date Range Filter Serializer

```python
class DateRangeFilterSerializer(serializers.Serializer):
    """Serializer for validating date range filters."""
    start_date = BSDateSerializerField(required=False)
    end_date = BSDateSerializerField(required=False)
    fiscal_year = serializers.IntegerField(required=False)
    quarter = serializers.IntegerField(required=False, min_value=1, max_value=4)
    
    def validate(self, data):
        """Validate and compute date range."""
        start_date = data.get('start_date')
        end_date = data.get('end_date')
        fiscal_year = data.get('fiscal_year')
        quarter = data.get('quarter')
        
        # If fiscal year/quarter provided, compute dates
        if fiscal_year:
            if quarter:
                start_date = fiscal.get_quarter_start(fiscal_year, quarter, as_ad=True)
                end_date = fiscal.get_quarter_end(fiscal_year, quarter, as_ad=True)
            else:
                start_date = fiscal.get_fiscal_year_start(fiscal_year, as_ad=True)
                end_date = fiscal.get_fiscal_year_end(fiscal_year, as_ad=True)
            
            data['computed_start'] = start_date
            data['computed_end'] = end_date
        
        # Validate date range
        if start_date and end_date:
            if end_date < start_date:
                raise serializers.ValidationError(
                    "End date must be after start date."
                )
        
        return data

class ReportViewSet(viewsets.ViewSet):
    @action(detail=False, methods=['get'])
    def sales(self, request):
        """Get sales report with flexible date filtering."""
        filter_serializer = DateRangeFilterSerializer(data=request.query_params)
        filter_serializer.is_valid(raise_exception=True)
        
        start = filter_serializer.validated_data.get('computed_start')
        end = filter_serializer.validated_data.get('computed_end')
        
        if start and end:
            sales = Sale.objects.filter(date__range=[start, end])
        else:
            sales = Sale.objects.all()
        
        serializer = SaleSerializer(sales, many=True)
        return Response(serializer.data)

# API Requests:
# GET /api/reports/sales/?start_date=2080-01-01&end_date=2080-12-30
# GET /api/reports/sales/?fiscal_year=2080
# GET /api/reports/sales/?fiscal_year=2080&quarter=2
```

## Pagination and Filtering

### Date-Based Filtering

```python
from django_filters import rest_framework as filters
from bikram_sambat_fields import fiscal

class EventFilter(filters.FilterSet):
    # Filter by exact date
    date = filters.CharFilter(field_name='event_date')
    
    # Filter by date range
    date_from = filters.CharFilter(field_name='event_date', lookup_expr='gte')
    date_to = filters.CharFilter(field_name='event_date', lookup_expr='lte')
    
    # Filter by BS year
    bs_year = filters.NumberFilter(field_name='event_date', lookup_expr='bs_year')
    
    class Meta:
        model = Event
        fields = ['date', 'date_from', 'date_to', 'bs_year']

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    filterset_class = EventFilter

# API Requests:
# GET /api/events/?date=2080-07-10
# GET /api/events/?date_from=2080-01-01&date_to=2080-12-30
# GET /api/events/?bs_year=2080
```

## Error Handling

### Custom Error Messages

```python
class EventSerializer(serializers.ModelSerializer):
    event_date = BSDateSerializerField(
        error_messages={
            'required': 'कृपया मिति प्रविष्ट गर्नुहोस्।',
            'invalid': 'मान्य विक्रम संवत मिति प्रविष्ट गर्नुहोस्।',
            'null': 'मिति खाली हुन सक्दैन।'
        }
    )
    
    class Meta:
        model = Event
        fields = ['name', 'event_date']
```

### Handling Invalid Dates

```python
# Invalid date string
data = {'name': 'Event', 'event_date': 'invalid-date'}
serializer = EventSerializer(data=data)
serializer.is_valid()  # False
print(serializer.errors)
# {'event_date': ['मान्य विक्रम संवत मिति प्रविष्ट गर्नुहोस्।']}

# Invalid month
data = {'name': 'Event', 'event_date': '2080-13-01'}
serializer = EventSerializer(data=data)
serializer.is_valid()  # False
```

## Tips and Best Practices

### 1. Use Read-Only for Auto Fields

```python
class ArticleSerializer(serializers.ModelSerializer):
    created_at = BSDateTimeSerializerField(read_only=True)
    updated_at = BSDateTimeSerializerField(read_only=True)
```

### 2. Provide Help Text

```python
class EventSerializer(serializers.Serializer):
    event_date = BSDateSerializerField(
        help_text="Enter date in Bikram Sambat format (YYYY-MM-DD)"
    )
```

### 3. Use SerializerMethodField for Computed Values

```python
class EventSerializer(serializers.ModelSerializer):
    fiscal_year = serializers.SerializerMethodField()
    
    def get_fiscal_year(self, obj):
        fy = fiscal.get_fiscal_year(obj.event_date)
        return f"{fy}/{fy + 1}"
```

### 4. Validate Against Current Date

```python
def validate_event_date(self, value):
    import bikram_sambat
    if value < bikram_sambat.date.today():
        raise serializers.ValidationError(
            "Event date cannot be in the past."
        )
    return value
```

## Next Steps

- Learn about [Model Fields](model-fields.md)
- Explore [Form Fields](form-fields.md)
- Check out [Fiscal Year Utilities](fiscal-year.md)
