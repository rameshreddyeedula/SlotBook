from django.conf import settings
from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    duration_minutes = models.PositiveIntegerField(default=30)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class Appointment(models.Model):
    STATUS_CHOICES = [
        ("Booked", "Booked"),
        ("Completed", "Completed"),
        ("Cancelled", "Cancelled"),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    appointment_date = models.DateField()
    time_slot = models.CharField(max_length=20)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="Booked")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-appointment_date", "-time_slot"]
        constraints = [
            models.UniqueConstraint(
                fields=["service", "appointment_date", "time_slot"],
                condition=models.Q(status="Booked"),
                name="unique_active_service_slot",
            )
        ]

    def __str__(self):
        return f"{self.service} - {self.appointment_date} {self.time_slot}"
