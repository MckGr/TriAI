import pandas as pd

from backend.services.data_service import load_trainings, summary_by_sport

DATA_PATH = "data/sample_training.csv"


def _load():
    return load_trainings(DATA_PATH)


def get_training_summary(days: int = 28) -> list[dict]:
    df = _load()
    # Okno liczymy od ostatniego treningu w danych, a nie od dzisiaj.
    # Dane demonstracyjne kończą się w październiku, więc od dzisiejszej daty byłoby pusto.
    end = df["date"].max()
    start = end - pd.Timedelta(days=days)
    recent = df[df["date"] > start]
    return summary_by_sport(recent).reset_index().to_dict(orient="records")


def compare_disciplines() -> list[dict]:
    summary = summary_by_sport(_load())
    total = summary["duration_min"].sum()
    summary["share_of_time_pct"] = (summary["duration_min"] / total * 100).round(1)
    return summary.reset_index().to_dict(orient="records")


def calculate_weekly_load() -> list[dict]:
    df = _load()
    weekly = df.groupby(df["date"].dt.to_period("W").astype(str))["duration_min"].sum()
    return [{"week": week, "duration_min": int(minutes)} for week, minutes in weekly.items()]


TOOL_FUNCTIONS = {
    "get_training_summary": get_training_summary,
    "compare_disciplines": compare_disciplines,
    "calculate_weekly_load": calculate_weekly_load,
}

TOOL_SCHEMAS = [
    {
        "name": "get_training_summary",
        "description": "Sumuje dystans i czas treningów dla każdej dyscypliny z ostatnich N dni liczonych od ostatniego treningu w danych.",
        "input_schema": {
            "type": "object",
            "properties": {
                "days": {"type": "integer", "description": "Liczba dni wstecz, np. 7 lub 28"}
            },
            "required": [],
        },
    },
    {
        "name": "compare_disciplines",
        "description": "Porównuje dyscypliny (run, bike, swim) pod względem udziału w łącznym czasie treningu.",
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "calculate_weekly_load",
        "description": "Oblicza łączny czas treningu w każdym tygodniu. Używaj do pytań o zmiany w czasie.",
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
]
