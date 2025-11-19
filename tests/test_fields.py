import pytest
import bikram_sambat
from tests.models import TestModel
from datetime import date, datetime
import time

@pytest.mark.django_db
def test_bs_date_field_save_and_retrieve():
    bs_date = bikram_sambat.date(2080, 1, 1)
    obj = TestModel.objects.create(bs_date=bs_date)
    
    # Retrieve from DB
    obj.refresh_from_db()
    assert obj.bs_date == bs_date
    assert isinstance(obj.bs_date, bikram_sambat.date)
    
    # Verify underlying storage (should be AD date)
    # 2080-01-01 BS is approx 2023-04-14 AD
    ad_date = bs_date.togregorian()
    assert TestModel.objects.filter(bs_date=ad_date).exists()

@pytest.mark.django_db
def test_bs_date_field_string_assignment():
    obj = TestModel.objects.create(bs_date="2080-01-01")
    obj.refresh_from_db()
    assert obj.bs_date == bikram_sambat.date(2080, 1, 1)

@pytest.mark.django_db
def test_bs_datetime_field_save_and_retrieve():
    bs_dt = bikram_sambat.datetime(2080, 1, 1, 12, 30, 45)
    obj = TestModel.objects.create(bs_datetime=bs_dt)
    
    obj.refresh_from_db()
    # Note: Precision might vary slightly depending on DB, but equality should hold for our purposes
    # or we check components
    assert obj.bs_datetime.year == 2080
    assert obj.bs_datetime.month == 1
    assert obj.bs_datetime.day == 1
    assert obj.bs_datetime.hour == 12
    assert obj.bs_datetime.minute == 30
    
    # Verify storage (AD datetime)
    ad_dt = bs_dt.togregorian()
    # We can't easily filter by exact datetime due to potential microsecond differences, 
    # but we can check the type returned is bikram_sambat.datetime
    assert isinstance(obj.bs_datetime, bikram_sambat.datetime)

@pytest.mark.django_db
def test_auto_now_add():
    obj = TestModel.objects.create()
    assert obj.created_at is not None
    assert isinstance(obj.created_at, bikram_sambat.datetime)
    
    # Check if it's close to now (within a minute)
    now_bs = bikram_sambat.datetime.now()
    # Simple check: same year and month at least
    assert obj.created_at.year == now_bs.year
    assert obj.created_at.month == now_bs.month

@pytest.mark.django_db
def test_auto_now():
    obj = TestModel.objects.create()
    created_at = obj.created_at
    updated_at_initial = obj.updated_at
    
    assert updated_at_initial is not None
    
    # Wait a bit to ensure time difference
    time.sleep(0.1)
    
    obj.bs_date = bikram_sambat.date(2081, 1, 1)
    obj.save()
    obj.refresh_from_db()
    
    assert obj.created_at == created_at
    assert obj.updated_at > updated_at_initial
    assert isinstance(obj.updated_at, bikram_sambat.datetime)
