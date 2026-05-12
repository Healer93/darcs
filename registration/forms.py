from django import forms
from .models import Registration, Payment


class TenantRegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = [
            'firstname',
            'lastname',
            'othernames',
            'age',
            'gender',
            'nationality',
            'occupation',
            'phone',
            'email',
            'residentialaddress',
            'id_type',
            'id_number',
            'id_expiry_date',
            'photo',
            'property_type',
            'property_location',
            'property_number',
            'monthly_amount',
            'date_of_commencement',
            'emergency_contact_name',
            'emergency_contact_phone'
        ]


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = [
            'year',
            'month',
            'property_number',
            'amount_due',
            'amount_paid',
            'payment_date',
            'receipt_number'
        ]

