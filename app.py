import streamlit as st
import pandas as pd

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("/home/sonia/GIT/variant-analysis-genetic-disease/results/scored_variants.csv")

st.set_page_config(page_title="Variant Analysis Dashboard", layout="wide")

# -----------------------------
# TITLE
# -----------------------------
st.title("Variant Analysis for Genetic Disease")

st.markdown("""
Interactive dashboard for exploring disease-associated genetic variants.
""")

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.header("Filters")

gene_filter = st.sidebar.multiselect(
    "Select Gene",
    options=df["DISEASE_GENE"].unique()
)

priority_filter = st.sidebar.multiselect(
    "Select Priority",
    options=df["PRIORITY"].unique()
)

min_score = float(df["SCORE"].min())
max_score = float(df["SCORE"].max())

if min_score == max_score:
    st.sidebar.warning(f"All variants have the same SCORE: {min_score}")
    score_range = (min_score, max_score)
else:
    score_range = st.sidebar.slider(
        "Score Range",
        min_score,
        max_score,
        (min_score, max_score)
    )

# -----------------------------
# FILTER DATA
# -----------------------------
filtered = df.copy()

if gene_filter:
    filtered = filtered[filtered["DISEASE_GENE"].isin(gene_filter)]

if priority_filter:
    filtered = filtered[filtered["PRIORITY"].isin(priority_filter)]

filtered = filtered[
    (filtered["SCORE"] >= score_range[0]) &
    (filtered["SCORE"] <= score_range[1])
]

# -----------------------------
# KPIs
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Variants", len(df))
col2.metric("Filtered Variants", len(filtered))
col3.metric("High Priority", len(filtered[filtered["PRIORITY"] == "HIGH PRIORITY"]))

# -----------------------------
# TABLE VIEW
# -----------------------------
st.subheader("Variant Table")

st.dataframe(
    filtered[["CHROM", "POS", "DISEASE_GENE", "CLNSIG", "SCORE", "PRIORITY"]],
    use_container_width=True
)

# -----------------------------
# TOP VARIANTS
# -----------------------------
st.subheader("Top Ranked Variants")

st.dataframe(
    filtered.sort_values(by="SCORE", ascending=False).head(10),
    use_container_width=True
)

# -----------------------------
# SIMPLE VISUALIZATION
# -----------------------------
st.subheader("Score Distribution")

st.bar_chart(filtered["SCORE"])