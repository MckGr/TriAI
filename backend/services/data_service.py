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
    # Check for required columns
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        errors.append(f"Missing required columns: {', '.join(missing_columns)}")
        return errors
    
    # Check for allowed sports
    unknown = set(df["sport"].unique()) - ALLOWED_SPORTS
    if unknown:
        errors.append(f"Nieznane dyscypliny: {', '.join(sorted(unknown))}")


    # Check for negative values in distance and duration
    negative_values = df[(df["distance_km"] < 0) | (df["duration_min"] < 0)]
    if not negative_values.empty:
        errors.append("Negative values found in distance_km or duration_min")

    # Check for empty values in required columns
    if df[REQUIRED_COLUMNS].isna().any().any():
        errors.append("Są puste wartości w wymaganych kolumnach")

    return errors

