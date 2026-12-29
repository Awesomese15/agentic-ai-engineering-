from datetime import datetime
from decimal import Decimal

from agent.flight.domain.flight import Flight

flight = Flight(
    flight_number="AI202",
    airline="Air India",
    origin="Guwahati",
    destination="Delhi",
    departure_time=datetime.fromisoformat("2027-01-15T08:00:00+05:30"),
    arrival_time=datetime.fromisoformat("2027-01-15T10:30:00+05:30"),
    price=Decimal("5500.00"),
    currency="INR",
    available_seats=12,
)

print(flight)