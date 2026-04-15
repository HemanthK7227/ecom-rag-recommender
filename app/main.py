from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.core.logging import setup_logging

setup_logging()

app = FastAPI(
    title="E-commerce Product Recommendation RAG",
    description="Hybrid RAG system for personalized product recommendations",
    version="1.0.0",
)

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(router, prefix="/api/v1")

@app.get("/health")
def health():
    return {"status": "healthy", "version": "1.0.0"}
