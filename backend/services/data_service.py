import pandas as pd


def load_trainings(path):
    df = pd.read_csv(path, parse_dates=["date"])
    return df

def summary_by_sport(df):
    return df.groupby("sport")[["distance_km", "duration_min"]].sum()



REQUIRED_COLUMNS = ["date", "sport", "distance_km", "duration_min", "avg_hr"]
ALLOWED_SPORTS = {"run", "bike", "swim"}


def validate_trainings(df):
    errors = []

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        errors.append(f"Brakuje kolumn: {', '.join(missing)}")
        return errors

    if df[REQUIRED_COLUMNS].isna().any().any():
        errors.append("Są puste wartości w wymaganych kolumnach")

    unknown = set(df["sport"].unique()) - ALLOWED_SPORTS
    if unknown:
        errors.append(f"Nieznane dyscypliny: {', '.join(sorted(unknown))}")

    for col in ["distance_km", "duration_min", "avg_hr"]:
        if (df[col] <= 0).any():
            errors.append(f"Kolumna {col} zawiera wartości <= 0")

    return errors
