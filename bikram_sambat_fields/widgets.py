from django import forms

class BSDateInput(forms.DateInput):
    class Media:
        # css = {
        #     'all': ('css/bikram-sambat-calendar.css',)
        # }
        # js = ('js/bikram-sambat-calendar.js',)
        pass

    def __init__(self, attrs=None, format=None):
        super().__init__(attrs, format)
        self.attrs.update({
            'placeholder': 'YYYY-MM-DD (Bikram Sambat)',
        })

class BSDateTimeInput(forms.DateTimeInput):
    class Media:
        pass

    def __init__(self, attrs=None, format=None):
        super().__init__(attrs, format)
        self.attrs.update({
            'placeholder': 'YYYY-MM-DD HH:MM:SS (Bikram Sambat)',
        })
