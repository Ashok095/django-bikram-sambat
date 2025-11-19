import pytest
from django import forms
from bikram_sambat_fields.widgets import BSDateInput, BSDateTimeInput

def test_bs_date_input_widget():
    widget = BSDateInput()
    assert widget.attrs['placeholder'] == 'YYYY-MM-DD (Bikram Sambat)'
    
    html = widget.render('name', 'value')
    assert 'placeholder="YYYY-MM-DD (Bikram Sambat)"' in html

def test_bs_datetime_input_widget():
    widget = BSDateTimeInput()
    assert widget.attrs['placeholder'] == 'YYYY-MM-DD HH:MM:SS (Bikram Sambat)'
    
    html = widget.render('name', 'value')
    assert 'placeholder="YYYY-MM-DD HH:MM:SS (Bikram Sambat)"' in html
