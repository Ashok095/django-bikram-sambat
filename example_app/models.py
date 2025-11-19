from django.db import models
from bikram_sambat_fields.fields import BSDateField, BSDateTimeField

class Event(models.Model):
    title = models.CharField(max_length=100)
    date = BSDateField()
    created_at = BSDateTimeField(auto_now_add=True)
    updated_at = BSDateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} on {self.date}"
