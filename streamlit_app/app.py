import streamlit as st
import requests

API_URL = "http://localhost:8000/api/v1"

st.set_page_config(page_title="Product Recommender", page_icon="🛍️", layout="wide")
st.title("🛍️ E-commerce Product Recommendation RAG")
st.caption("Describe what you're looking for in plain English and get personalized recommendations.")

with st.sidebar:
    st.header("Settings")
    user_id = st.text_input("User ID", value="user_123")
    top_k = st.slider("Number of recommendations", 1, 10, 5)
    st.divider()
    st.markdown("**How it works:**")
    st.markdown("1. Your query is embedded semantically")
    st.markdown("2. ChromaDB retrieves top candidates")
    st.markdown("3. BM25 re-ranks by keyword match")
    st.markdown("4. GPT-4o explains each recommendation")

query = st.text_input("What are you looking for?",
    placeholder="e.g. lightweight glasses for long office hours")

if st.button("Get Recommendations", type="primary") and query:
    with st.spinner("Finding the best products for you..."):
        try:
            resp = requests.post(f"{API_URL}/recommend", json={
                "query": query, "user_id": user_id, "top_k": top_k
            })
            data = resp.json()

            st.success(f"Found {len(data['recommendations'])} recommendations")
            st.info(f"**Overall reasoning:** {data['reasoning']}")

            for i, rec in enumerate(data["recommendations"], 1):
                with st.expander(f"#{i} — {rec['name']} | ${rec['price']}", expanded=i<=3):
                    col1, col2 = st.columns([2, 1])
                    with col1:
                        st.write(f"**Category:** {rec['category']}")
                        st.write(f"**Description:** {rec['description']}")
                        st.write(f"**Why this?** {rec['explanation']}")
                    with col2:
                        st.metric("Match Score", f"{rec['score']:.2f}")
                        st.metric("Price", f"${rec['price']}")
        except Exception as e:
            st.error(f"API error: {e}. Make sure the FastAPI server is running on port 8000.")
