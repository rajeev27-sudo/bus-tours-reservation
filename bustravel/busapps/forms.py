from django import forms # type: ignore
from .models import Location, Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['from_location', 'to_location', 'date_in', 'seat_list']

    from_location = forms.ModelChoiceField(queryset=Location.objects.all(), label="From:")
    to_location = forms.ModelChoiceField(queryset=Location.objects.all(), label="To:")
