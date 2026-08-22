from dataclasses import dataclass


@dataclass
class Settings:
    # MongoDB
    DATABASE_NAME: str = "trading_rag"
    DATABASE_HOST: str = "mongodb://trading_rag:trading_rag@127.0.0.1:27017"

    # Qdrant
    USE_QDRANT_CLOUD: bool = False
    QDRANT_DATABASE_HOST: str = "localhost"
    QDRANT_DATABASE_PORT: int = 6333

    # Retrieval
    TEXT_EMBEDDING_MODEL_ID: str = "sentence-transformers/all-MiniLM-L6-v2"
    RERANKING_CROSS_ENCODER_MODEL_ID: str = "cross-encoder/ms-marco-MiniLM-L-4-v2"
    RAG_MODEL_DEVICE: str = "cpu"

    # LLM 
    OPENAI_MODEL_ID = "gpt-4o-mini"


settings = Settings()
