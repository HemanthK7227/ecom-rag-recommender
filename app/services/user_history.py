import logging

logger = logging.getLogger(__name__)

# Simulated in-memory user history store
# In production: replace with Redis or DynamoDB
USER_HISTORY: dict[str, dict] = {
    "user_123": {
        "preferred_categories": ["Eyeglasses", "Sunglasses"],
        "price_range": (50, 150),
        "viewed_products": ["P001", "P003"],
    }
}

class UserHistoryService:
    def get_context(self, user_id: str) -> str:
        """Return user history as a text context string for the LLM."""
        history = USER_HISTORY.get(user_id)
        if not history:
            return "No prior history available for this user."
        return (
            f"User preferences: categories={history.get('preferred_categories')}, "
            f"price range=${history.get('price_range', ('any','any'))[0]}"
            f"-${history.get('price_range', ('any','any'))[1]}, "
            f"previously viewed product IDs={history.get('viewed_products')}."
        )

    def boost_by_history(self, candidates: list[dict], user_id: str) -> list[dict]:
        """Boost scores for products matching user's preferred categories."""
        history = USER_HISTORY.get(user_id, {})
        preferred = history.get("preferred_categories", [])
        for c in candidates:
            if c.get("category") in preferred:
                c["final_score"] = round(c.get("final_score", 0) * 1.15, 3)
        return sorted(candidates, key=lambda x: x.get("final_score", 0), reverse=True)
