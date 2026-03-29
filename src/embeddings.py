from langchain_community.embeddings import HuggingFaceEmbeddings
from src.config import get_settings


def get_embedding_model():
    settings = get_settings()
    return HuggingFaceEmbeddings(model_name=settings.embedding_model)
