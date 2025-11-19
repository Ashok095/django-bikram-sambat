import os
import django
from django.conf import settings

if not settings.configured:
    settings.configure(
        DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}},
        INSTALLED_APPS=['bikram_sambat_fields', 'tests'],
        USE_TZ=True,
    )
    django.setup()

from tests.models import TestModel
import bikram_sambat

# Create tables
from django.db import connection
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(TestModel)

# Test string assignment
print("Testing string assignment...")
obj = TestModel.objects.create(bs_date="2080-01-01")
print(f"Assigned string: '2080-01-01'")
print(f"Result type: {type(obj.bs_date)}")
print(f"Result value: {obj.bs_date}")
print(f"Expected: {bikram_sambat.date(2080, 1, 1)}")
print(f"Match: {obj.bs_date == bikram_sambat.date(2080, 1, 1)}")

# Debug the flow
print("\nDebug flow:")
from bikram_sambat_fields.fields import BSDateField
field = BSDateField()

# What happens in to_python
print("Testing to_python:")
result = field.to_python("2080-01-01")
print(f"to_python('2080-01-01') = {result} (type: {type(result)})")

# What happens when we parse it
print("\nTesting fromisoformat:")
try:
    parsed = bikram_sambat.date.fromisoformat("2080-01-01")
    print(f"fromisoformat('2080-01-01') = {parsed}")
except Exception as e:
    print(f"fromisoformat failed: {e}")
