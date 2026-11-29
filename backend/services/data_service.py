import pandas as pd


def load_trainings(path):
    df = pd.read_csv(path, parse_dates=["date"])
    return df

def summary_by_sport(df):
    return df.groupby("sport")[["distance_km", "duration_min"]].sum()

