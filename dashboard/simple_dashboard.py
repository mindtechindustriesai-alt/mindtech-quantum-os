import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(page_title="MindTech Quantum OS", page_icon="⚛️")

st.title("⚛️ MindTech Quantum OS")
st.markdown("### Africa's First Quantum Operating System")

API_URL = "http://localhost:8000"

try:
    response = requests.get(f"{API_URL}/health")
    if response.status_code == 200:
        st.success("✅ Connected to Quantum API")
    else:
        st.error("❌ API Error")
except:
    st.error("❌ Cannot connect to API - Make sure API is running on port 8000")

if st.button("🚀 Run Quantum Circuit"):
    with st.spinner("Processing..."):
        try:
            response = requests.get(f"{API_URL}/api/v1/quantum/bell")
            if response.status_code == 200:
                data = response.json()
                st.success(f"✅ Correlation: {data['correlation']}%")
                
                # Simple bar chart
                import matplotlib.pyplot as plt
                fig, ax = plt.subplots()
                ax.bar(data['measurements'].keys(), data['measurements'].values())
                st.pyplot(fig)
            else:
                st.error("API Error")
        except Exception as e:
            st.error(f"Error: {e}")

st.markdown("---")
st.caption("MindTech Quantum OS - Building Africa's Quantum Future")
