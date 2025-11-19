import os
import django
from django.conf import settings

# Configure Django settings
if not settings.configured:
    settings.configure(
        DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}},
        INSTALLED_APPS=[
            'bikram_sambat_fields',
        ],
        USE_TZ=True,
    )
    django.setup()

from django import forms
from django.db import models
from bikram_sambat_fields import forms as bs_forms
from bikram_sambat_fields import fields as bs_fields
import bikram_sambat
import datetime

def test_form_parsing():
    print("\n--- Testing Form Parsing ---")
    class TestForm(forms.Form):
        bs_date = bs_forms.BSDateField()

    # 2080-01-01 in BS is roughly mid-April 2023 in AD.
    # If parsed as AD, 2080-01-01 AD is far in the future.
    bs_date_str = "2080-01-01"
    form = TestForm(data={'bs_date': bs_date_str})
    
    if form.is_valid():
        cleaned_date = form.cleaned_data['bs_date']
        print(f"Input: {bs_date_str}")
        print(f"Cleaned Data Type: {type(cleaned_date)}")
        print(f"Cleaned Data: {cleaned_date}")
        
        # Check if it matches expected BS date
        expected_bs = bikram_sambat.date(2080, 1, 1)
        if cleaned_date == expected_bs:
            print("SUCCESS: Form parsed BS date string correctly.")
        else:
            print(f"FAILURE: Form parsed incorrectly. Expected {expected_bs}, got {cleaned_date}")
            # Debugging what happened
            if isinstance(cleaned_date, bikram_sambat.date):
                print(f"Converted back to AD: {cleaned_date.to_ad()}")
    else:
        print("Form is invalid:", form.errors)

def test_model_field_auto_now():
    print("\n--- Testing Model Field auto_now ---")
    
    # Define a test model
    class TestModel(models.Model):
        created_at = bs_fields.BSDateTimeField(auto_now_add=True)
        updated_at = bs_fields.BSDateTimeField(auto_now=True)
        
        class Meta:
            app_label = 'bikram_sambat_fields'

    # Create the table
    from django.db import connection
    with connection.schema_editor() as schema_editor:
        schema_editor.create_model(TestModel)

    # Create an instance
    instance = TestModel.objects.create()
    
    print(f"Created instance.")
    print(f"created_at type: {type(instance.created_at)}")
    print(f"created_at value: {instance.created_at}")
    
    if isinstance(instance.created_at, bikram_sambat.datetime):
        print("SUCCESS: auto_now_add populated with BS datetime.")
    else:
        print("FAILURE: auto_now_add populated with AD datetime (or other).")

    # Update instance
    import time
    time.sleep(1)
    instance.save()
    
    print(f"Updated instance.")
    print(f"updated_at type: {type(instance.updated_at)}")
    print(f"updated_at value: {instance.updated_at}")

    if isinstance(instance.updated_at, bikram_sambat.datetime):
        print("SUCCESS: auto_now populated with BS datetime.")
    else:
        print("FAILURE: auto_now populated with AD datetime.")

if __name__ == "__main__":
    try:
        test_form_parsing()
        test_model_field_auto_now()
    except Exception as e:
        print(f"An error occurred: {e}")
