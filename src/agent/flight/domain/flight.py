
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field, model_validator


class Flight(BaseModel):
    flight_number: str
    airline: str
    origin: str
    destination: str

    departure_time: datetime
    arrival_time: datetime

    price: Decimal = Field(gt=0)
    currency: str = "INR"
    available_seats: int = Field(ge=0)

    @model_validator(mode="after")
    def validate_flight_details(self):
        if self.origin.casefold() == self.destination.casefold():
            raise ValueError("Origin and destination cannot be the same")

        if self.arrival_time <= self.departure_time:
            raise ValueError("Arrival time must be after departure time")

        if self.departure_time.tzinfo is None or self.arrival_time.tzinfo is None:
            raise ValueError("Flight times must include timezone information")

        return self
