import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))
from app.services.bm25_reranker import BM25Reranker

SAMPLE = [
    {"product_id": "P1", "name": "Lightweight Titanium Eyeglasses", "description": "office use anti-glare", "tags": "lightweight office", "semantic_score": 0.8, "final_score": 0.8},
    {"product_id": "P2", "name": "Polarized Sunglasses", "description": "outdoor sports UV400", "tags": "sports outdoor", "semantic_score": 0.6, "final_score": 0.6},
    {"product_id": "P3", "name": "Reading Glasses", "description": "magnified lenses for reading", "tags": "reading magnified", "semantic_score": 0.5, "final_score": 0.5},
]

def test_reranker_returns_top_k():
    r = BM25Reranker()
    results = r.rerank("lightweight office glasses", SAMPLE, top_k=2)
    assert len(results) == 2

def test_reranker_boosts_relevant():
    r = BM25Reranker()
    results = r.rerank("lightweight office glasses", SAMPLE, top_k=3)
    assert results[0]["product_id"] == "P1"

def test_reranker_adds_bm25_score():
    r = BM25Reranker()
    results = r.rerank("polarized sunglasses", SAMPLE, top_k=3)
    assert all("bm25_score" in res for res in results)
