# website/forms.py

import re
from django import forms
from django.utils import timezone
from .models import VisitBooking


class VisitBookingForm(forms.ModelForm):
    class Meta:
        model = VisitBooking
        fields = [
            'full_name',
            'mobile_number',
            'garment',
            'preferred_date',
            'area_pincode',
            'preferred_time',
            'notes',
        ]

    def clean_mobile_number(self):
        raw = self.cleaned_data.get('mobile_number', '')
        digits = re.sub(r'\D', '', raw)

        # Strip leading country code 91 if 12 digits
        if len(digits) == 12 and digits.startswith('91'):
            digits = digits[2:]

        if len(digits) != 10:
            raise forms.ValidationError("Enter a valid 10-digit mobile number.")

        return digits

    def clean_preferred_date(self):
        preferred_date = self.cleaned_data.get('preferred_date')
        if preferred_date and preferred_date < timezone.localdate():
            raise forms.ValidationError("Please choose today or a future date.")
        return preferred_date