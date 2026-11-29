import pandas as pd


def load_trainings(path):
    df = pd.read_csv(path, parse_dates=["date"])
    return df
