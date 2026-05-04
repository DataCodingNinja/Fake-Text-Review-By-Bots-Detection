# app.py
"""
Simple Streamlit app to explore flagged reviews produced by model.py
Run: streamlit run app.py
Requires: outputs/flagged_reviews.csv, outputs/metrics.csv, outputs/roc.png
"""
import streamlit as st
import pandas as pd
import os

OUTPUT_DIR = "outputs"
FLAGGED = os.path.join(OUTPUT_DIR, "flagged_reviews.csv")
METRICS = os.path.join(OUTPUT_DIR, "metrics.csv")
ROC = os.path.join(OUTPUT_DIR, "roc.png")
CM = os.path.join(OUTPUT_DIR, "confusion_matrix.png")

st.set_page_config(page_title="Fake Review Detector", layout="wide")
st.title("Fake Review / Bot Detection — Explorer")

if not os.path.exists(FLAGGED):
    st.error("Run model.py first to generate outputs in outputs/")
    st.stop()

df = pd.read_csv(FLAGGED)
metrics = pd.read_csv(METRICS) if os.path.exists(METRICS) else None

st.sidebar.header("Filters")
min_prob = st.sidebar.slider("Minimum predicted probability", 0.0, 1.0, 0.7, 0.01)
min_rating = st.sidebar.slider("Minimum rating", 1, 5, 1)
product = st.sidebar.text_input("Filter product_id (leave blank = all)")
user = st.sidebar.text_input("Filter user_id (leave blank = all)")

subset = df[df["pred_prob"] >= min_prob]
subset = subset[subset["rating"] >= min_rating]
if product:
    subset = subset[subset["product_id"] == product]
if user:
    subset = subset[subset["user_id"] == user]

st.header("Model metrics")
if metrics is not None:
    st.table(metrics)

st.header("ROC")
if os.path.exists(ROC):
    st.image(ROC, use_column_width=False, width=600)
if os.path.exists(CM):
    st.image(CM, width=400)

st.header(f"Flagged reviews (N={len(subset)})")
st.dataframe(subset[["id","user_id","product_id","rating","pred_prob","pred_label","text"]].reset_index(drop=True))

st.markdown("### Top flagged examples")
for _, row in subset.head(10).iterrows():
    st.write(f"**id {row['id']} | user {row['user_id']} | product {row['product_id']} | prob {row['pred_prob']:.2f}**")
    st.write(row["text"])
    st.markdown("---")
