from abc import ABC, abstractmethod

from agent.flight.domain.flight import Flight
from agent.flight.domain.search import FlightSearchRequest


class FlightProvider(ABC):

    @abstractmethod
    def search_flights(self, request: FlightSearchRequest) -> list[Flight]:
                """
        Search available flights based on the given request.

        Returns a list of matching flights.
        """
    pass