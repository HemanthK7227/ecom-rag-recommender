# E-commerce Product Recommendation RAG

> A hybrid RAG system that combines semantic search with collaborative filtering to recommend products based on natural language queries — inspired by real-world e-commerce personalization at scale.

Built by **Hemanth Kumar** | Machine Learning Engineer

---

## Overview

Users describe what they want in plain English:

- *"I need lightweight glasses for long office hours"*
- *"Show me budget-friendly sunglasses for outdoor sports"*
- *"Something stylish for a formal dinner under $100"*

The system retrieves semantically matched products from a vector-indexed catalog, re-ranks them using BM25 + user history, and generates a personalized recommendation explanation via LLM.

---

## Architecture

```
User Query + User History
         │
         ▼
  Query Embedding (OpenAI)
         │
         ▼
  ChromaDB Semantic Search (top-20)
         │
         ▼
  BM25 Keyword Re-ranker (top-5)
         │
         ▼
  User History Personalization Filter
         │
         ▼
  LLM Explanation Generator (GPT-4o)
         │
         ▼
  Personalized Recommendations + Reasoning
```

---

## Folder Structure

```
ecom-rag-recommender/
│
├── app/
│   ├── main.py                        # FastAPI entry point
│   ├── api/
│   │   ├── routes.py                  # /recommend, /ingest, /health
│   │   └── schemas.py                 # Pydantic models
│   ├── core/
│   │   ├── config.py                  # Settings via .env
│   │   └── logging.py                 # Structured logging
│   ├── models/
│   │   └── embeddings.py              # Embedding model wrapper
│   ├── services/
│   │   ├── catalog_loader.py          # Load & index product catalog (CSV/JSON)
│   │   ├── vector_store.py            # ChromaDB vector store
│   │   ├── bm25_reranker.py           # BM25 keyword re-ranker
│   │   ├── recommendation_pipeline.py # End-to-end pipeline
│   │   └── user_history.py            # User behavior context builder
│   └── utils/
│       ├── product_formatter.py       # Format product data for LLM context
│       └── metrics.py                 # Track engagement metrics
│
├── data/
│   ├── catalog/                       # Raw product CSV/JSON files
│   ├── processed/                     # ChromaDB index files
│   └── sample/
│       └── sample_products.csv        # Sample product catalog (100 items)
│
├── streamlit_app/
│   └── app.py                         # Interactive Streamlit demo UI
│
├── scripts/
│   ├── ingest_catalog.py              # CLI: ingest product catalog
│   ├── generate_sample_data.py        # Generate synthetic product data
│   └── evaluate_recommendations.py    # Evaluate precision@k, NDCG
│
├── tests/
│   ├── unit/
│   │   ├── test_bm25_reranker.py
│   │   └── test_product_formatter.py
│   └── integration/
│       └── test_recommendation_pipeline.py
│
├── notebooks/
│   └── exploration.ipynb
│
├── docs/
│   └── architecture.md
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

---

## Tech Stack

| Layer | Tool |
|---|---|
| LLM | OpenAI GPT-4o |
| Embeddings | text-embedding-3-small |
| Vector Store | ChromaDB |
| Re-ranking | BM25 (rank-bm25) |
| RAG Framework | LangChain |
| API | FastAPI + Uvicorn |
| Demo UI | Streamlit |
| Experiment Tracking | MLflow |
| Testing | Pytest |

---

## Quickstart

### 1. Clone and install

```bash
git clone https://github.com/hemanthkumar/ecom-rag-recommender.git
cd ecom-rag-recommender
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Add your OPENAI_API_KEY in .env
```

### 3. Generate sample data

```bash
python scripts/generate_sample_data.py
```

### 4. Ingest product catalog

```bash
python scripts/ingest_catalog.py --input data/sample/sample_products.csv
```

### 5. Run the API

```bash
python -m uvicorn app.main:app --reload --port 8000
```

### 6. Run the Streamlit demo

```bash
streamlit run streamlit_app/app.py
```

### 7. Get recommendations

```bash
curl -X POST http://localhost:8000/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "query": "lightweight glasses for long office hours",
    "user_id": "user_123",
    "top_k": 5
  }'
```

Response:
```json
{
  "recommendations": [
    {
      "product_id": "P001",
      "name": "AirLight Pro Frames",
      "price": 89.99,
      "category": "Eyeglasses",
      "explanation": "These frames weigh only 12g and feature anti-fatigue lenses..."
    }
  ],
  "reasoning": "Based on your query for office use, I prioritized lightweight frames with blue-light filtering...",
  "query": "lightweight glasses for long office hours"
}
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /recommend | Get personalized product recommendations |
| POST | /ingest | Upload and index a product catalog |
| GET | /health | Health check |
| GET | /docs | Swagger UI |

---

## Key Implementation Details

### Hybrid Search Strategy
1. ChromaDB semantic search retrieves top-20 candidates
2. BM25 re-ranker scores candidates against original query keywords
3. User history filter boosts previously liked categories
4. Final top-5 passed to LLM for explanation generation

### Personalization
User history injected as context:
- Previously viewed categories
- Price range preferences
- Past purchase history (simulated)

### MLflow Tracking
Tracks per experiment:
- Embedding model used
- Retrieval strategy (semantic only vs hybrid)
- Precision@5 and NDCG scores
- Average latency per recommendation

---

## Environment Variables

```env
OPENAI_API_KEY=sk-...
CHROMA_PERSIST_DIR=data/processed/chroma
EMBEDDING_MODEL=text-embedding-3-small
LLM_MODEL=gpt-4o
TOP_K_SEMANTIC=20
TOP_K_FINAL=5
MLFLOW_TRACKING_URI=./mlruns
```

---

## Roadmap

- [ ] Add real-time user behavior tracking via Kafka
- [ ] A/B testing framework for retrieval strategies
- [ ] Deploy to AWS Lambda + API Gateway
- [ ] Fine-tune embedding model on product descriptions
- [ ] Add image-based search (multimodal RAG)

---

## License

MIT License

---

*Inspired by production recommendation systems built at Lenskart serving 100K+ users.*
