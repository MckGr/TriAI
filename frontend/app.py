import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

from backend.services.data_service import (
    load_trainings,
    summary_by_sport,
    validate_trainings,
)

st.set_page_config(page_title="TriCoach AI", layout="wide")
st.title("TriCoach AI")

uploaded = st.file_uploader("Wgraj plik CSV z treningami", type="csv")
source = uploaded if uploaded is not None else ROOT / "data" / "sample_training.csv"

if uploaded is None:
    st.info("Pokazuję dane demonstracyjne (syntetyczne).")

df = load_trainings(source)

errors = validate_trainings(df)
if errors:
    for error in errors:
        st.error(error)
    st.stop()

summary = summary_by_sport(df)

st.subheader("Podsumowanie według dyscyplin")
st.dataframe(summary)

st.subheader("Dystans według dyscyplin (km)")
st.bar_chart(summary["distance_km"])
