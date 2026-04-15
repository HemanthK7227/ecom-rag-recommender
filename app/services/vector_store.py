import chromadb
import logging
from app.models.embeddings import get_embedding_model
from app.core.config import settings

logger = logging.getLogger(__name__)

class VectorStore:
    COLLECTION = "products"

    def __init__(self):
        self.client = chromadb.PersistentClient(path=settings.chroma_persist_dir)
        self.collection = self.client.get_or_create_collection(self.COLLECTION)
        self.embedder = get_embedding_model()

    def add_products(self, products: list[dict]):
        texts = [self._product_to_text(p) for p in products]
        embeddings = self.embedder.embed_documents(texts)
        self.collection.add(
            ids=[p["product_id"] for p in products],
            embeddings=embeddings,
            documents=texts,
            metadatas=products,
        )
        logger.info(f"Indexed {len(products)} products")

    def search(self, query: str, top_k: int = 20) -> list[dict]:
        query_vec = self.embedder.embed_query(query)
        results = self.collection.query(
            query_embeddings=[query_vec],
            n_results=min(top_k, self.collection.count() or 1),
            include=["metadatas", "distances", "documents"],
        )
        output = []
        for meta, dist in zip(results["metadatas"][0], results["distances"][0]):
            item = dict(meta)
            item["semantic_score"] = round(1 / (1 + dist), 3)
            output.append(item)
        return output

    def _product_to_text(self, p: dict) -> str:
        return (
            f"{p.get('name', '')} {p.get('category', '')} "
            f"{p.get('description', '')} {p.get('tags', '')}"
        )
