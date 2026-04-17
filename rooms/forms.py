from django import forms
from .models import Room, RoomCategory
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Field

class RoomCategoryForm(forms.ModelForm):
    class Meta:
        model = RoomCategory
        fields = ['name', 'description', 'price_per_night']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'price_per_night': forms.NumberInput(attrs={'min': 0, 'step': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.add_input(Submit('submit', 'Save Category', css_class='btn btn-primary'))

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if len(name) < 2:
            raise forms.ValidationError("Category name must be at least 2 characters.")
        return name


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ['room_number', 'category', 'status', 'price_per_night', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'price_per_night': forms.NumberInput(attrs={'min': 0, 'step': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('room_number', css_class='col-md-6'),
                Column('category', css_class='col-md-6'),
            ),
            Row(
                Column('status', css_class='col-md-6'),
                Column('price_per_night', css_class='col-md-6'),
            ),
            'description',
            Submit('submit', 'Register Room', css_class='btn btn-primary mt-2'),
        )

    def clean_room_number(self):
        room_number = self.cleaned_data.get('room_number', '').strip()
        if not room_number:
            raise forms.ValidationError("Room number cannot be blank.")
        return room_number

    def clean_price_per_night(self):
        price = self.cleaned_data.get('price_per_night')
        if price is None or price < 0:
            raise forms.ValidationError("Price must be a positive number.")
        return price
