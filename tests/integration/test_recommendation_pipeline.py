import os, pytest
pytestmark = pytest.mark.skipif(
    os.environ.get("INTEGRATION_TEST") != "1",
    reason="Requires ChromaDB index and OpenAI key"
)

def test_pipeline_returns_recommendations():
    from app.services.recommendation_pipeline import RecommendationPipeline
    pipeline = RecommendationPipeline()
    result = pipeline.recommend("lightweight office glasses", top_k=3)
    assert "recommendations" in result
    assert "reasoning" in result
