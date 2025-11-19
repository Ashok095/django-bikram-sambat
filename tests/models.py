from django.db import models
from bikram_sambat_fields.fields import BSDateField, BSDateTimeField

class TestModel(models.Model):
    bs_date = BSDateField(null=True, blank=True)
    bs_datetime = BSDateTimeField(null=True, blank=True)
    created_at = BSDateTimeField(auto_now_add=True, null=True)
    updated_at = BSDateTimeField(auto_now=True, null=True)
