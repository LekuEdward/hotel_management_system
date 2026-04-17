import re
from django import forms
from .models import Guest
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column

class GuestForm(forms.ModelForm):
    class Meta:
        model = Guest
        fields = ['first_name', 'last_name', 'email', 'phone', 'national_id', 'room', 'check_in_date', 'check_out_date']
        widgets = {
            'check_in_date': forms.DateInput(attrs={'type': 'date'}),
            'check_out_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('first_name', css_class='col-md-6'),
                Column('last_name', css_class='col-md-6'),
            ),
            Row(
                Column('email', css_class='col-md-6'),
                Column('phone', css_class='col-md-6'),
            ),
            Row(
                Column('national_id', css_class='col-md-6'),
                Column('room', css_class='col-md-6'),
            ),
            Row(
                Column('check_in_date', css_class='col-md-6'),
                Column('check_out_date', css_class='col-md-6'),
            ),
            Submit('submit', 'Save Guest', css_class='btn btn-primary mt-2'),
        )

    def _validate_name(self, field_name):
        value = self.cleaned_data.get(field_name, '').strip()
        if len(value) < 3:
            raise forms.ValidationError(f"Must be at least 3 characters.")
        if not re.match(r'^[A-Za-z\s\-]+$', value):
            raise forms.ValidationError("Must contain alphabets only.")
        return value

    def clean_first_name(self):
        return self._validate_name('first_name')

    def clean_last_name(self):
        return self._validate_name('last_name')

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if not phone:
            raise forms.ValidationError("Phone number cannot be blank.")
        return phone

    def clean_national_id(self):
        nid = self.cleaned_data.get('national_id', '').strip()
        if not nid:
            raise forms.ValidationError("National ID cannot be blank.")
        return nid

    def clean(self):
        cleaned = super().clean()
        check_in = cleaned.get('check_in_date')
        check_out = cleaned.get('check_out_date')
        if check_in and check_out and check_out <= check_in:
            raise forms.ValidationError("Check-out date must be after check-in date.")
        return cleaned
