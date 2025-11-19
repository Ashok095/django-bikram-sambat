Welcome to django-bikram-sambat's documentation!
====================================================

**django-bikram-sambat** provides native Bikram Sambat (BS) date and datetime support for Django and Django REST Framework, including powerful fiscal year utilities.

Quick Links
-----------

* :doc:`installation` - Get started with installation
* :doc:`model-fields` - Using BS dates in Django models
* :doc:`form-fields` - Using BS dates in Django forms
* :doc:`serializer-fields` - Using BS dates in DRF serializers
* :doc:`fiscal-year` - Fiscal year and quarter utilities

Features
--------

✨ **Native Django Integration**
   Model fields, form fields, and DRF serializers for BS dates

📅 **Automatic Conversion**
   Seamless conversion between Gregorian (AD) and Bikram Sambat calendars

🔍 **Query Support**
   Filter, order, and query BS dates like regular Django date fields

📊 **Fiscal Year Utilities**
   Built-in support for fiscal years and quarters (FY starts Shrawan 1)

⚙️ **Configurable**
   Customize fiscal year start via Django settings

✅ **Well-Tested**
   82+ comprehensive tests ensuring reliability

Quick Example
-------------

.. code-block:: python

    from django.db import models
    from bikram_sambat_fields import BSDateField, BSDateTimeField

    class Event(models.Model):
        name = models.CharField(max_length=100)
        event_date = BSDateField()
        created_at = BSDateTimeField(auto_now_add=True)

    # Create event
    import bikram_sambat
    event = Event.objects.create(
        name="Dashain 2080",
        event_date=bikram_sambat.date(2080, 7, 10)
    )

    # Query events
    events = Event.objects.filter(event_date__bs_year=2080)

Installation
------------

Install using pip:

.. code-block:: bash

    pip install django-bikram-sambat

Add to your ``INSTALLED_APPS``:

.. code-block:: python

    INSTALLED_APPS = [
        ...
        'bikram_sambat_fields',
    ]

Table of Contents
-----------------

.. toctree::
   :maxdepth: 2
   :caption: Getting Started

   installation
   quickstart

.. toctree::
   :maxdepth: 2
   :caption: User Guide

   model-fields
   form-fields
   serializer-fields
   fiscal-year

.. toctree::
   :maxdepth: 2
   :caption: Reference

   api-reference
   settings

.. toctree::
   :maxdepth: 1
   :caption: Additional Information

   changelog
   contributing
   license

Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
