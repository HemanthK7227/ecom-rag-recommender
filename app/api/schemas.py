from pydantic import BaseModel, Field
from typing import List, Optional

class RecommendRequest(BaseModel):
    query: str = Field(..., min_length=3, max_length=500)
    user_id: Optional[str] = "anonymous"
    top_k: int = Field(default=5, ge=1, le=20)

class ProductRecommendation(BaseModel):
    product_id: str
    name: str
    price: float
    category: str
    description: str
    explanation: str
    score: float

class RecommendResponse(BaseModel):
    recommendations: List[ProductRecommendation]
    reasoning: str
    query: str
    user_id: str

class IngestResponse(BaseModel):
    status: str
    products_indexed: int
