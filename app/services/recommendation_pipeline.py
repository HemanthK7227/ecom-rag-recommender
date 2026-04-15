from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from app.services.vector_store import VectorStore
from app.services.bm25_reranker import BM25Reranker
from app.services.user_history import UserHistoryService
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

RECOMMENDATION_PROMPT = PromptTemplate.from_template("""
You are a helpful shopping assistant for an eyewear store.

User query: {query}
User history: {user_history}

Based on the following products retrieved from our catalog, generate personalized
recommendation explanations for each product. Be specific about why each product
matches the user's query. Keep each explanation to 2 sentences.

Products:
{products}

Also provide a brief overall reasoning (1-2 sentences) for your selections.

Respond in this exact format:
REASONING: <overall reasoning>
EXPLANATIONS:
<product_id>: <explanation>
<product_id>: <explanation>
""")

class RecommendationPipeline:
    def __init__(self):
        self.vector_store = VectorStore()
        self.reranker = BM25Reranker()
        self.user_history = UserHistoryService()
        self.llm = ChatOpenAI(
            model=settings.llm_model,
            openai_api_key=settings.openai_api_key,
            temperature=0.3,
        )

    def recommend(self, query: str, user_id: str = "anonymous", top_k: int = 5) -> dict:
        # Step 1: Semantic retrieval
        candidates = self.vector_store.search(query, top_k=settings.top_k_semantic)
        if not candidates:
            return {"recommendations": [], "reasoning": "No products found in catalog."}

        # Step 2: BM25 re-ranking
        reranked = self.reranker.rerank(query, candidates, top_k=top_k)

        # Step 3: User history boosting
        reranked = self.user_history.boost_by_history(reranked, user_id)
        top_products = reranked[:top_k]

        # Step 4: LLM explanation generation
        user_ctx = self.user_history.get_context(user_id)
        products_text = "\n".join(
            f"ID:{p['product_id']} | {p['name']} | ${p.get('price','N/A')} | {p.get('description','')}"
            for p in top_products
        )

        prompt = RECOMMENDATION_PROMPT.format(
            query=query,
            user_history=user_ctx,
            products=products_text,
        )
        response = self.llm.invoke(prompt).content.strip()
        reasoning, explanations = self._parse_response(response)

        recommendations = []
        for p in top_products:
            recommendations.append({
                "product_id": p["product_id"],
                "name": p.get("name", ""),
                "price": float(p.get("price", 0)),
                "category": p.get("category", ""),
                "description": p.get("description", ""),
                "explanation": explanations.get(p["product_id"], "Great match for your query."),
                "score": p.get("final_score", 0.0),
            })

        logger.info(f"Returned {len(recommendations)} recommendations for query='{query}'")
        return {"recommendations": recommendations, "reasoning": reasoning}

    def _parse_response(self, response: str) -> tuple[str, dict]:
        reasoning = ""
        explanations = {}
        for line in response.splitlines():
            if line.startswith("REASONING:"):
                reasoning = line.replace("REASONING:", "").strip()
            elif ":" in line and not line.startswith("EXPLANATIONS"):
                pid, _, expl = line.partition(":")
                explanations[pid.strip()] = expl.strip()
        return reasoning, explanations
