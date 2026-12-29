
from langchain_core.messages import AIMessage

from agent.langchain.flight_agent import create_flight_agent


def main():
    agent = create_flight_agent()

    response = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": "What is the weather in Delhi?"
            }
        ]
    })

    for message in response["messages"]:

        print(f"\n{message.type}:")

        if message.content:
            print(message.content)

        if isinstance(message, AIMessage) and message.tool_calls:
            print("Tool calls:", message.tool_calls)


if __name__ == "__main__":
    main()