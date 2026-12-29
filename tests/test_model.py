from agent.langchain.model import create_chat_model

model = create_chat_model()

response = model.invoke("First tell your model name and then explain what an AI agent is in one sentence.")

print(response.content)