"""Evaluate recommendation quality using Precision@K."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.services.recommendation_pipeline import RecommendationPipeline
from app.utils.metrics import precision_at_k

TEST_CASES = [
    {"query": "lightweight office glasses", "relevant": ["P001", "P005", "P012"]},
    {"query": "polarized sunglasses for sports", "relevant": ["P020", "P033", "P045"]},
]

def main():
    pipeline = RecommendationPipeline()
    scores = []
    for tc in TEST_CASES:
        result = pipeline.recommend(tc["query"], top_k=5)
        recs = [r["product_id"] for r in result["recommendations"]]
        p_at_3 = precision_at_k(recs, tc["relevant"], k=3)
        p_at_5 = precision_at_k(recs, tc["relevant"], k=5)
        scores.append((p_at_3, p_at_5))
        print(f"Query: '{tc['query']}' | P@3={p_at_3:.2f} | P@5={p_at_5:.2f}")

    print(f"\nAvg P@3: {sum(s[0] for s in scores)/len(scores):.3f}")
    print(f"Avg P@5: {sum(s[1] for s in scores)/len(scores):.3f}")

if __name__ == "__main__":
    main()
