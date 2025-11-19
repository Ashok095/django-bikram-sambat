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

# Test direct field call
from bikram_sambat_fields.fields import BSDateField
field = BSDateField()

print("Field method tracing:")
print("\n1. to_python('2080-01-01'):")
result = field.to_python("2080-01-01")
print(f"   Result: {result} (type: {type(result)})")

print("\n2. get_prep_value(result):")
prep_result = field.get_prep_value(result)
print(f"   Result: {prep_result} (type: {type(prep_result)})")

print("\n3. from_db_value(prep_result, None, None):")
db_result = field.from_db_value(prep_result, None, None)
print(f"   Result: {db_result} (type: {type(db_result)})")

# Now test with the model
print("\n\nModel test:")
obj = TestModel(bs_date="2080-01-01")
print(f"Before save - obj.bs_date: {obj.bs_date} (type: {type(obj.bs_date)})")

obj.save()
print(f"After save - obj.bs_date: {obj.bs_date} (type: {type(obj.bs_date)})")

obj.refresh_from_db()
print(f"After refresh - obj.bs_date: {obj.bs_date} (type: {type(obj.bs_date)})")
