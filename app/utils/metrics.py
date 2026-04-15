import logging
logger = logging.getLogger(__name__)

def precision_at_k(recommended: list[str], relevant: list[str], k: int) -> float:
    top_k = recommended[:k]
    hits = sum(1 for r in top_k if r in relevant)
    return hits / k if k > 0 else 0.0

def log_recommendation_event(user_id: str, query: str, product_ids: list[str]):
    logger.info(f"RECOMMEND | user={user_id} | query='{query}' | products={product_ids}")
