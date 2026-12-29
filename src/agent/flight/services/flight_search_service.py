from agent.flight.domain.flight import Flight
from agent.flight.domain.search import FlightSearchRequest
from agent.flight.providers.base import FlightProvider


class FlightSearchService:
    def __init__(self, provider: FlightProvider) -> None:
          self.provider = provider

    def search_flights(self, request : FlightSearchRequest) -> list[Flight]:
         flights = self.provider.search_flights(request)
         return sorted(flights, key=lambda flight: flight.price)