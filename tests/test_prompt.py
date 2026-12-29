
from agent.langchain.model import create_chat_model
from agent.langchain.prompts import flight_assistant_prompt


model = create_chat_model()

chain = flight_assistant_prompt | model

response = chain.invoke({
    "user_request": (
        "Find flights from Guwahati to Delhi "
        "for January 15, 2027."
    ),
    "context": "The user is travelling alone."
})

print(response.content)
