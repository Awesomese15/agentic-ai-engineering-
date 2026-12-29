from agent.langchain.config import Settings, get_settings
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

def create_chat_model(settings : Settings | None = None) -> BaseChatModel:
     settings = settings or get_settings()


     if(settings.llm_provider == "openai"):
        return ChatOpenAI(
            model = settings.openai_model,
            api_key= settings.openai_api_key.get_secret_value()
        )

     return ChatOllama(
        model= settings.ollama_model,
        base_url= settings.ollama_base_url
     )
