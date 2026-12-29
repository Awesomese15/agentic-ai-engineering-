
from datetime import datetime
from decimal import Decimal

from src.agent.flight.domain.flight import Flight
from src.agent.flight.domain.search import FlightSearchRequest
from src.agent.flight.providers.base import FlightProvider


class MockFlightProvider(FlightProvider):

    def __init__(self):
        self._flights = [
            Flight(
                flight_number="AI202",
                airline="Air India",
                origin="Guwahati",
                destination="Delhi",
                departure_time=datetime.fromisoformat(
                    "2027-01-15T08:00:00+05:30"
                ),
                arrival_time=datetime.fromisoformat(
                    "2027-01-15T10:30:00+05:30"
                ),
                price=Decimal("5500.00"),
                currency="INR",
                available_seats=12,
            ),
            Flight(
                flight_number="6E301",
                airline="IndiGo",
                origin="Guwahati",
                destination="Delhi",
                departure_time=datetime.fromisoformat(
                    "2027-01-15T12:00:00+05:30"
                ),
                arrival_time=datetime.fromisoformat(
                    "2027-01-15T14:35:00+05:30"
                ),
                price=Decimal("4800.00"),
                currency="INR",
                available_seats=8,
            ),
            Flight(
                flight_number="UK711",
                airline="Air India Express",
                origin="Guwahati",
                destination="Delhi",
                departure_time=datetime.fromisoformat(
                    "2027-01-15T18:00:00+05:30"
                ),
                arrival_time=datetime.fromisoformat(
                    "2027-01-15T20:40:00+05:30"
                ),
                price=Decimal("6200.00"),
                currency="INR",
                available_seats=5,
            ),
        ]

    def search_flights(
        self,
        request: FlightSearchRequest,
    ) -> list[Flight]:

        return [
            flight
            for flight in self._flights
            if flight.origin.casefold() == request.origin.casefold()
            and flight.destination.casefold() == request.destination.casefold()
            and flight.departure_time.date() == request.departure_date
            and flight.available_seats >= request.passengers
        ]
