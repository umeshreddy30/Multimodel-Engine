import streamlit as st
import requests
import os
from PIL import Image

# --- CONFIGURATION ---
# We force the backend URL to localhost
API_URL = "http://localhost:5000"

# Path to images (Goes up one level from 'frontend' to 'data')
IMAGE_DIR = "../data" 

st.set_page_config(page_title="Multimodal Search", layout="wide")

# --- HEADER ---
st.title("🔎 AI Visual Search")

# --- SIDEBAR ---
with st.sidebar:
    st.header("Controls")
    if st.button("🔄 Re-Index Images"):
        with st.spinner("Indexing images..."):
            try:
                # Connect to Backend
                response = requests.post(f"{API_URL}/trigger-indexing")
                if response.status_code == 200:
                    data = response.json()
                    st.success(f"Success! Found {data.get('count', 0)} images.")
                else:
                    st.error(f"Error: {response.text}")
            except Exception as e:
                st.error(f"Backend is not running! ({e})")

# --- MAIN SEARCH ---
query = st.text_input("What are you looking for?", placeholder="e.g., 'A red car'")

if query:
    try:
        # Search Backend
        payload = {"query": query, "top_k": 5}
        response = requests.post(f"{API_URL}/search", json=payload)
        
        if response.status_code == 200:
            results = response.json()
            
            if not results:
                st.warning("No results found. Did you click 'Re-Index'?")
            else:
                st.subheader("Top Matches")
                cols = st.columns(3)
                
                for idx, item in enumerate(results):
                    col = cols[idx % 3]
                    filename = item['metadata']['filename']
                    
                    # Construct full path to image
                    filepath = os.path.join(IMAGE_DIR, filename)
                    
                    with col:
                        # Check if file exists before trying to open
                        if os.path.exists(filepath):
                            image = Image.open(filepath)
                            st.image(image, use_container_width=True)
                            st.caption(f"Score: {item['score']:.2f}")
                        else:
                            st.error(f"Image missing on disk: {filename}")
                            st.code(f"Looking at: {os.path.abspath(filepath)}")
        else:
            st.error(f"Backend Error: {response.status_code}")
            
    except Exception as e:
        st.error(f"Connection Error. Is Terminal 2 running? \nDetails: {e}")