
from langchain.agents import create_agent

from agent.langchain.model import create_chat_model
from agent.langchain.tools.weather import get_weather


SYSTEM_PROMPT = """
You are an intelligent travel assistant.

Your responsibilities:
1. Help users find suitable flights.
2. Understand departure and destination locations.
3. Understand travel dates and passenger requirements.
4. Provide weather information when relevant.

Rules:
- Never invent flight availability or prices.
- Use available tools when they can help answer the user.
- Never claim a booking is confirmed unless the booking
  provider explicitly confirms it.
- Ask for missing essential information.
- Be concise and helpful.
"""


def create_flight_agent():
    model = create_chat_model()

    agent = create_agent(
        model=model,
        tools=[get_weather],
        system_prompt=SYSTEM_PROMPT,
    )

    return agent
