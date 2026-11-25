from datetime import date, time, timedelta

from django.core.management.base import BaseCommand

from backend.booking_service.accounts.models import User
from backend.booking_service.trips.models import Bus, Trip


class Command(BaseCommand):
    help = "Create an admin user, some buses and sample trips."

    def handle(self, *args, **options):
        if not User.objects.filter(email="admin@busgo.dz").exists():
            User.objects.create_superuser("admin@busgo.dz", "admin12345", full_name="Admin")

        buses = []
        for plate, capacity in [("16-1234-31", 50), ("31-5678-31", 40), ("09-4321-16", 30)]:
            bus, _ = Bus.objects.get_or_create(plate_number=plate, defaults={"capacity": capacity})
            buses.append(bus)

        # origin, destination, departure, arrival, price
        routes = [
            ("Algiers", "Oran", time(8, 0), time(14, 30), 1800),
            ("Oran", "Algiers", time(9, 0), time(15, 30), 1800),
            ("Algiers", "Constantine", time(7, 0), time(13, 0), 1500),
            ("Boumerdes", "Tizi Ouzou", time(10, 0), time(11, 30), 400),
        ]

        count = 0
        for day in range(1, 6):
            for i, (origin, destination, departure, arrival, price) in enumerate(routes):
                _, created = Trip.objects.get_or_create(
                    origin=origin,
                    destination=destination,
                    departure_date=date.today() + timedelta(days=day),
                    departure_time=departure,
                    defaults={"bus": buses[i % len(buses)], "arrival_time": arrival, "price": price},
                )
                if created:
                    count += 1

        self.stdout.write(self.style.SUCCESS(f"Created {count} trips. Admin: admin@busgo.dz / admin12345"))
