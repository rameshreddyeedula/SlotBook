from django.core.management.base import BaseCommand
from appointments.models import Service


class Command(BaseCommand):
    help = "Create the sample SlotBook services without creating a demo user."

    def handle(self, *args, **options):
        services = [
            ("General Consultation", "A standard 30-minute consultation.", 30, "500.00"),
            ("Dental Check-up", "Routine dental check-up.", 45, "700.00"),
            ("Eye Consultation", "Basic eye examination.", 30, "600.00"),
            ("Health Consultation", "General health and wellness consultation.", 60, "900.00"),
        ]
        for name, description, duration, price in services:
            Service.objects.get_or_create(
                name=name,
                defaults={
                    "description": description,
                    "duration_minutes": duration,
                    "price": price,
                },
            )
        self.stdout.write(self.style.SUCCESS("Sample services are ready. No user account was created."))
