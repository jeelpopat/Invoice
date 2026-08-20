from django import forms
from .models import invoice

class InvoiceForm(forms.ModelForm):
    class Meta:
        model = invoice
        fields = ['invoice_number', 'customer_name', 'amount', 'is_paid', 'note']
        widgets = {
            'invoice_number': forms.TextInput(attrs={'class': 'form-control'}),
            'customer_name': forms.TextInput(attrs={'class': 'form-control'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'note': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'is_paid': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }