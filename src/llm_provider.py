import os
from src.config import get_settings


def get_llm(temperature: float = 0.2):
    """Return a chat model based on environment configuration.

    Supported providers:
    - ollama (default)
    - openai
    - gemini
    """
    settings = get_settings()
    provider = settings.llm_provider

    if provider == "ollama":
        from langchain_community.chat_models import ChatOllama
        return ChatOllama(model=settings.ollama_model, temperature=temperature)

    if provider == "openai":
        if not os.getenv("OPENAI_API_KEY"):
            raise ValueError("OPENAI_API_KEY is not set.")
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=settings.openai_model, temperature=temperature)

    if provider == "gemini":
        if not os.getenv("GEMINI_API_KEY"):
            raise ValueError("GEMINI_API_KEY is not set.")
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(model=settings.gemini_model, temperature=temperature)

    raise ValueError(f"Unsupported LLM_PROVIDER: {provider}")
