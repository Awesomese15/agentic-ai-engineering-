
from langchain_core.messages import HumanMessage, SystemMessage

from agent.langchain.model import create_chat_model
from agent.langchain.tools.weather import get_weather


model = create_chat_model()

# Make the tool available to the model.
model_with_tools = model.bind_tools([get_weather])

messages = [
    SystemMessage(
        content="You are a helpful travel assistant. "
                "Use the weather tool when the user asks about weather."
    ),
    HumanMessage(
        content="What is the current weather in Delhi?"
    )
]

# First model invocation.
response = model_with_tools.invoke(messages)

print("AI response:")
print(response)

# Check whether the model requested a tool.
if response.tool_calls:

    for tool_call in response.tool_calls:

        if tool_call["name"] == "get_weather":

            # Our application executes the requested tool.
            tool_result = get_weather.invoke(tool_call["args"])

            print("\nTool result:")
            print(tool_result)

            # Send the result back to the model.
            messages.append(response)

            from langchain_core.messages import ToolMessage

            messages.append(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call["id"]
                )
            )

            # Second model invocation.
            final_response = model_with_tools.invoke(messages)

            print("\nFinal answer:")
            print(final_response.content)

else:
    print("The model did not request a tool.")
    print(response.content)
