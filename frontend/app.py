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

from ai.llm import ask_trainer
#########################################################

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

#########################################################

question = st.text_input(
    "Pytanie",
    placeholder="Np. 'Jakie są moje średnie tempo i tętno w biegach?'",
)

if st.button("Zapytaj") and question.strip():
   with st.spinner("Trener analizuje dane ..."):
    try:
        result = ask_trainer(question, summary.to_string())
    except Exception as e:
        st.error(f"Wystąpił błąd: {e}")
    else:
        st.markdown(f"**Odpowiedź trenera:** {result.answer}")

        st.markdown("**Wyjaśnienie:**")
        for fact in result.key_facts:
            st.markdown(f"- {fact}")

        if result.warnings:
            st.markdown("**Ostrzeżenia:**")
            for warning in result.warnings:
                st.warning(warning)    



   