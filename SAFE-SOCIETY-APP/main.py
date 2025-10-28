import streamlit as st
from modules import credit_card_fraud, debit_card_fraud, fake_news_detection, fake_recommendation_system

# Page config and dark theme CSS
st.set_page_config(page_title="SAFE SOCIETY APP", layout="wide", initial_sidebar_state="expanded")

# Dark theme CSS (neon accents)
dark_css = """
<style>
body { background-color: #0b0f12; color: #e6f2ff; }
[data-testid="stSidebar"] { background-color: #071018; }
.stButton>button { background-color:#0ff6d2; color:#001; border-radius:8px; padding:8px 12px; }
h1, h2, h3, h4, h5 { color: #bfeee0; }
.card { background: linear-gradient(135deg, rgba(255,255,255,0.03), rgba(0,0,0,0.25)); padding:16px; border-radius:12px; box-shadow: 0 8px 24px rgba(2,6,23,0.6); }
.neon { color: #00ffe1; text-shadow: 0 0 6px rgba(0,255,225,0.22); }
.small-muted { color: #9aa6af; font-size:12px; }
</style>
"""
st.markdown(dark_css, unsafe_allow_html=True)

# App header
st.markdown("<h1 class='neon'>SAFE SOCIETY APP</h1>", unsafe_allow_html=True)
st.markdown("<div class='small-muted'>An all-in-one safety detection dashboard — Dark & Modern theme ⚡</div>", unsafe_allow_html=True)
st.write("---")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Credit Card Fraud", "Debit Card Fraud", "Fake News", "Fake Recommendation", "About"])

if page == "Home":
    st.subheader("Welcome")
    st.write("Use the sidebar to navigate between modules. Each module contains placeholder code you can expand with your models.")
    st.info("This is a starter template. Replace placeholder functions in `modules/` with your model inference code.")
    st.write("---")
    st.markdown("## Quick actions")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.button("Run Credit Card Check")
    with col2:
        st.button("Run News Check")
    with col3:
        st.button("Run Recommendation Check")

elif page == "Credit Card Fraud":
    st.header("Credit Card Fraud Detection")
    st.write("Upload transaction CSV (or use sample) and run detection.")
    uploaded = st.file_uploader("Upload transactions CSV", type=["csv"])
    if uploaded is not None:
        import pandas as pd
        df = pd.read_csv(uploaded)
        st.dataframe(df.head())
        if st.button("Run fraud scan"):
            results = credit_card_fraud.scan_transactions(df)
            st.dataframe(results.head())

elif page == "Debit Card Fraud":
    st.header("Debit Card Fraud Detection")
    st.write("Upload transactions CSV (or use sample) and run detection.")
    uploaded = st.file_uploader("Upload debit transactions CSV", type=["csv"], key="debit")
    if uploaded is not None:
        import pandas as pd
        df = pd.read_csv(uploaded)
        st.dataframe(df.head())
        if st.button("Run debit fraud scan"):
            results = debit_card_fraud.scan_transactions(df)
            st.dataframe(results.head())

elif page == "Fake News":
    st.header("Fake News Detection")
    article = st.text_area("Paste article or news text here")
    if st.button("Check news for fakeness"):
        if not article.strip():
            st.warning("Please paste some text to analyze.")
        else:
            label, score = fake_news_detection.predict(article)
            st.success(f"Label: {label} (score: {score:.3f})")

elif page == "Fake Recommendation":
    st.header("Fake Recommendation System")
    st.write("This module contains a placeholder recommender you can replace with your own logic.")
    user_text = st.text_input("Describe user preferences (e.g., 'likes electronics, suspicious purchases')")
    if st.button("Get recommendations"):
        recs = fake_recommendation_system.recommend(user_text)
        st.write(recs)

elif page == "About":
    st.header("About SAFE SOCIETY APP")
    st.write("Created as a modular starter template for safety and fraud detection systems.")
    st.markdown("**Author:** Ruby")
    st.markdown("**Theme:** Dark & Modern (neon accents)")
