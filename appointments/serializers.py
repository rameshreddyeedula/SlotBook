from rest_framework import serializers
from .models import Appointment

class AppointmentSerializer(serializers.ModelSerializer):
    service_name = serializers.CharField(source="service.name", read_only=True)

    class Meta:
        model = Appointment
        fields = [
            "id", "service", "service_name", "appointment_date",
            "time_slot", "notes", "status", "created_at"
        ]
        read_only_fields = ["status", "created_at"]
