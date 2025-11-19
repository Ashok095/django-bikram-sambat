from rest_framework import serializers
from bikram_sambat_fields.serializers import BSDateField, BSDateTimeField
from .models import Event

class EventSerializer(serializers.ModelSerializer):
    date = BSDateField()
    created_at = BSDateTimeField(read_only=True)
    updated_at = BSDateTimeField(read_only=True)

    class Meta:
        model = Event
        fields = '__all__'
