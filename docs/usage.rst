Usage
=====

Models
------

.. code-block:: python

    from django.db import models
    from bikram_sambat_fields.fields import BSDateField, BSDateTimeField

    class MyModel(models.Model):
        my_date = BSDateField()
        my_datetime = BSDateTimeField(auto_now_add=True)
        updated_at = BSDateTimeField(auto_now=True)

    # BSDateTimeField supports standard Django arguments:
    # - auto_now_add: Automatically set the field to now when the object is first created.
    # - auto_now: Automatically set the field to now every time the object is saved.
    # - null, blank, default, etc.

Django Rest Framework
---------------------

The fields are automatically handled by DRF ModelSerializer.

.. code-block:: python

    from rest_framework import serializers
    from .models import MyModel

    class MyModelSerializer(serializers.ModelSerializer):
        class Meta:
            model = MyModel
            fields = '__all__'

The API will return dates in Bikram Sambat format (YYYY-MM-DD).
