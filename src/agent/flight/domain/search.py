
from datetime import date
from enum import Enum

from pydantic import BaseModel, Field, field_validator, model_validator


class CabinClass(str, Enum):
    ECONOMY = "economy"
    PREMIUM_ECONOMY = "premium_economy"
    BUSINESS = "business"
    FIRST = "first"

class FlightSearchRequest(BaseModel):
    origin: str
    destination: str
    departure_date: date
    return_date: date | None = None
    passengers: int = Field(default=1, ge=1, le=9)
    cabin_class: CabinClass = CabinClass.ECONOMY

    @field_validator("origin", "destination")
    @classmethod
    def validate_location(cls, value: str) -> str:
        value = value.strip()

        if not value: 
            raise ValueError("Location can not be empty")
        
        return value

    @model_validator(mode= "after")
    def validate_flights_date_and_locations(self):
        if(self.origin.casefold() == self.destination.casefold):
            raise ValueError("Origin and destination cannot be the same")
        
        if self.departure_date < date.today():
            raise ValueError("Departure date cannot be in the past")
        
        if(self.return_date is not None and self.return_date < self.departure_date):
            raise ValueError("Return date cannot be before departure date")
        
        return self


    