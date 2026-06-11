import streamlit as st
import pandas as pd
import requests
from dotenv import load_dotenv
import os
import time
import sys

# Load API Key
load_dotenv()
api_key = os.getenv("grok_key")

# Streamlit Cloud Secret fallback
if not api_key and "grok_key" in st.secrets:
    api_key = st.secrets["grok_key"]

# Ensure groq can be imported
try:
    import groq
    from groq import Groq
    if not api_key:
        st.error("GROQ API Key not found. Please set 'grok_key' in your environment variables or Streamlit Secrets.")
        st.stop()
    client = Groq(api_key=api_key)
    groq_available = True
except Exception as e:
    st.error(f"Groq initialization error: {e}")
    groq_available = False
    st.stop()

# Page Config
st.set_page_config(
    page_title="SureBright Prospect Analyzer",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 SureBright Prospect Analyzer")
st.caption("Built by Samarth")

st.subheader("Send current analysis to n8n")
user_input = st.text_area("Type your prompt here:", placeholder="Optional note to send to n8n")

if st.button("Send to n8n"):
    n8n_url = "http://localhost:5678/webhook-test/8b015fd4-fe61-4e35-b912-9598440b49ed"
    payload = {"my_prompt": user_input or ""}
    try:
        with st.spinner("Sending to n8n..."):
            response = requests.post(n8n_url, json=payload, timeout=60)
            response.raise_for_status()
        st.success("Sent to n8n successfully.")
        st.write("n8n response:", response.text)
    except Exception as e:
        st.error(f"n8n error: {e}")

# Upload CSV
uploaded_file = st.file_uploader(
    "Upload Prospect CSV",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Prospects")

    st.dataframe(df)

    if st.button("Analyze Prospects"):

        results = []

        for company in df["Company"]:

            prompt = f"""
You are a GTM Engineer at SureBright.

Analyze this company:

{company}

Return:

# Company Summary

# Products Sold

# Why Extended Warranties Matter

# SureBright Fit Score (1-10)

# Revenue Opportunity

# Personalized Outreach Email

Keep it concise and practical.
"""

            try:
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.7,
                    max_tokens=1024
                )
                result = response.choices[0].message.content
                results.append(result)
                    
            except Exception as e:
                results.append(f"ERROR: {str(e)}")

            time.sleep(15)

        df["Analysis"] = results

        st.success("Analysis Complete")

        # --- Automatic n8n Trigger ---
        n8n_url = "http://localhost:5678/webhook-test/8b015fd4-fe61-4e35-b912-9598440b49ed"
        # Converting the results to a list of dicts for n8n to process easily
        n8n_payload = df.to_dict(orient='records')
        
        try:
            with st.spinner("Pushing results to n8n automation..."):
                n8n_response = requests.post(n8n_url, json={"prospect_analysis": n8n_payload}, timeout=60)
                n8n_response.raise_for_status()
            st.success("Automation triggered: Data sent to n8n.")
        except Exception as e:
            st.warning(f"Analysis finished, but n8n push failed: {e}")
        # -----------------------------

        st.dataframe(df)

        csv = df.to_csv(index=False)

        st.download_button(
            "Download Results",
            csv,
            "surebright_analysis.csv",
            "text/csv"
        )