# dataset_utils.py

import pandas as pd
import streamlit as st

@st.cache_data
def load_dataset(path: str = "data/resumes.csv"):
    """Load resume dataset from CSV."""
    return pd.read_csv(path)

def build_resume_text_from_dataset(row: pd.Series) -> str:
    """Convert a dataset row into a single text block for TF-IDF."""
    skip_cols = {"Email", "Phone", "id", "ID"}
    parts = []
    for col in row.index:
        if col not in skip_cols and not pd.isna(row[col]):
            parts.append(f"{col}: {row[col]}")
    return "\n".join(parts)
