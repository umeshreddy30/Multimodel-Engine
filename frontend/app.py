import streamlit as st
import requests
import os
from PIL import Image

API_URL = "http://backend:5000"
IMAGE_MOUNT_PATH = "/data" # Docker volume path

st.set_page_config(page_title="Multimodal AI Search", layout="wide")

st.title("🔍 AI Multimodal Search Engine")
st.markdown("Search your image library using natural language.")

# Sidebar for controls
with st.sidebar:
    st.header("Settings")
    if st.button("Re-Index Images"):
        with st.spinner("Indexing..."):
            try:
                res = requests.post(f"{API_URL}/trigger-indexing")
                st.success("Indexing Complete!")
            except Exception as e:
                st.error(f"Failed to trigger index: {e}")

# Search Input
query = st.text_input("Describe the image you are looking for:", placeholder="e.g., a cat sitting on a sofa")

if query:
    try:
        response = requests.post(f"{API_URL}/search", json={"query": query, "top_k": 6})
        results = response.json()
        
        st.subheader("Results")
        cols = st.columns(3)
        
        for idx, item in enumerate(results):
            col = cols[idx % 3]
            # Map backend path to frontend container path
            # Note: We share the same /data volume
            filename = item['metadata']['filename']
            filepath = os.path.join(IMAGE_MOUNT_PATH, filename)
            
            with col:
                try:
                    image = Image.open(filepath)
                    st.image(image, use_container_width=True)
                    st.caption(f"Score: {item['score']:.4f}")
                except FileNotFoundError:
                    st.error(f"Image not found: {filename}")
                    
    except Exception as e:
        st.error(f"Error connecting to backend: {e}")