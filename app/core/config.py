from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str = ""
    chroma_persist_dir: str = "data/processed/chroma"
    embedding_model: str = "text-embedding-3-small"
    llm_model: str = "gpt-4o"
    top_k_semantic: int = 20
    top_k_final: int = 5
    mlflow_tracking_uri: str = "./mlruns"

    class Config:
        env_file = ".env"

settings = Settings()
