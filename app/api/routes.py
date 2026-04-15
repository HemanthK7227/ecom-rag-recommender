from fastapi import APIRouter, UploadFile, File, HTTPException
from app.api.schemas import RecommendRequest, RecommendResponse, IngestResponse
from app.services.recommendation_pipeline import RecommendationPipeline
import logging

logger = logging.getLogger(__name__)
router = APIRouter()
pipeline = RecommendationPipeline()

@router.post("/recommend", response_model=RecommendResponse)
async def recommend(request: RecommendRequest):
    try:
        result = pipeline.recommend(
            query=request.query,
            user_id=request.user_id,
            top_k=request.top_k,
        )
        return RecommendResponse(**result, query=request.query, user_id=request.user_id)
    except Exception as e:
        logger.error(f"Recommendation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/ingest", response_model=IngestResponse)
async def ingest(file: UploadFile = File(...)):
    if not file.filename.endswith((".csv", ".json")):
        raise HTTPException(status_code=400, detail="Only CSV or JSON files supported")
    contents = await file.read()
    from app.services.catalog_loader import CatalogLoader
    loader = CatalogLoader()
    count = loader.ingest_bytes(contents, filename=file.filename)
    return IngestResponse(status="success", products_indexed=count)
