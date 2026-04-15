# Architecture Notes

## Hybrid Retrieval Strategy

1. ChromaDB semantic search — dense vector similarity (top-20 candidates)
2. BM25 re-ranking — sparse keyword scoring (60% semantic + 40% BM25)
3. User history boosting — 15% score boost for preferred categories
4. LLM explanation — GPT-4o generates personalized reasoning per product

## Why Hybrid?

Pure semantic search misses exact keyword matches (e.g. "polarized").
Pure BM25 misses semantic intent (e.g. "office use" → anti-glare, blue-light).
Combining both gives the best of both worlds.

## Scaling to Production

- Replace in-memory user history with Redis
- Use Kafka for real-time behavior event streaming
- Deploy ChromaDB as a standalone service
- Add A/B testing framework for retrieval strategy comparison
