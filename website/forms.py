# website/forms.py

from django import forms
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