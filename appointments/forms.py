from django import forms
from django.utils import timezone
from .models import Appointment

TIME_SLOTS = [
    ("09:00 AM", "09:00 AM"),
    ("10:00 AM", "10:00 AM"),
    ("11:00 AM", "11:00 AM"),
    ("12:00 PM", "12:00 PM"),
    ("02:00 PM", "02:00 PM"),
    ("03:00 PM", "03:00 PM"),
    ("04:00 PM", "04:00 PM"),
    ("05:00 PM", "05:00 PM"),
]

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["service", "appointment_date", "time_slot", "notes"]
        widgets = {
            "appointment_date": forms.DateInput(attrs={"type": "date"}),
            "time_slot": forms.Select(choices=TIME_SLOTS),
            "notes": forms.Textarea(attrs={"rows": 3, "placeholder": "Optional notes"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["service"].queryset = self.fields["service"].queryset.filter(is_active=True)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"

    def clean_appointment_date(self):
        date = self.cleaned_data["appointment_date"]
        if date < timezone.localdate():
            raise forms.ValidationError("Please choose today or a future date.")
        return date

    def clean(self):
        cleaned = super().clean()
        service = cleaned.get("service")
        date = cleaned.get("appointment_date")
        slot = cleaned.get("time_slot")
        if service and date and slot:
            conflict = Appointment.objects.filter(
                service=service, appointment_date=date,
                time_slot=slot, status="Booked"
            )
            if self.instance.pk:
                conflict = conflict.exclude(pk=self.instance.pk)
            if conflict.exists():
                raise forms.ValidationError("This service time slot is already booked. Please choose another.")
        return cleaned
