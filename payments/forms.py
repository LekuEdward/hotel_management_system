from django import forms
from .models import Payment
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['guest', 'room', 'amount', 'payment_type', 'payment_date', 'notes']
        widgets = {
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
            'amount': forms.NumberInput(attrs={'min': 1, 'step': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['guest'].required = False
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('guest', css_class='col-md-6'),
                Column('room', css_class='col-md-6'),
            ),
            Row(
                Column('amount', css_class='col-md-6'),
                Column('payment_type', css_class='col-md-6'),
            ),
            'payment_date',
            'notes',
            Submit('submit', 'Record Payment', css_class='btn btn-primary mt-2'),
        )

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount is None or amount <= 0:
            raise forms.ValidationError("Amount must be greater than zero.")
        return amount

    def clean_payment_date(self):
        date = self.cleaned_data.get('payment_date')
        if not date:
            raise forms.ValidationError("Payment date cannot be blank.")
        return date
