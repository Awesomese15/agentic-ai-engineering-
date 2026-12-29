
from langchain_core.tools import tool


@tool
def get_weather(location: str) -> str:
    """
    Get current weather information for a given location.

    Args:
        location: City name for which weather is requested.
    """

    # Temporary mock implementation.
    # We will integrate a real weather API later.

    mock_weather = {
        "Delhi": "Temperature: 22°C, Condition: Sunny",
        "Guwahati": "Temperature: 25°C, Condition: Cloudy",
        "Mumbai": "Temperature: 30°C, Condition: Humid",
    }

    return mock_weather.get(
        location,
        f"No mock weather data available for {location}."
    )
