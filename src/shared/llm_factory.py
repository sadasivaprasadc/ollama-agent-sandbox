from langchain_ollama import ChatOllama
from src.shared.config import settings

def get_ollama_llm(model_name: str | None = None, temperature: float = 0.0) -> ChatOllama:
    return ChatOllama(
        model=model_name or settings.OLLAMA_MODEL,
        base_url=settings.OLLAMA_BASE_URL,
        temperature=temperature,
    )
