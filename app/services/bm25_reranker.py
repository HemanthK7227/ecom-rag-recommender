from rank_bm25 import BM25Okapi
import logging

logger = logging.getLogger(__name__)

class BM25Reranker:
    def rerank(self, query: str, candidates: list[dict], top_k: int = 5) -> list[dict]:
        """Re-rank candidates using BM25 keyword scoring."""
        if not candidates:
            return []

        corpus = [
            f"{c.get('name','')} {c.get('description','')} {c.get('tags','')}".lower().split()
            for c in candidates
        ]
        bm25 = BM25Okapi(corpus)
        query_tokens = query.lower().split()
        scores = bm25.get_scores(query_tokens)

        for i, candidate in enumerate(candidates):
            candidate["bm25_score"] = float(scores[i])
            candidate["final_score"] = round(
                0.6 * candidate.get("semantic_score", 0) + 0.4 * float(scores[i]), 3
            )

        reranked = sorted(candidates, key=lambda x: x["final_score"], reverse=True)
        logger.info(f"BM25 reranked {len(candidates)} candidates → top {top_k}")
        return reranked[:top_k]
