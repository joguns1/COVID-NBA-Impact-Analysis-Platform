import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

def _fallback_df():
    # tiny fallback sample if you haven't placed OWID CSV yet
    df = pd.DataFrame({
        "location": ["United States"]*7,
        "date": pd.date_range("2020-07-01", periods=7, freq="D"),
        "new_cases": [1000, 1200, 1100, 1500, 1700, 1800, 1600],
        "new_deaths": [10, 12, 11, 14, 15, 18, 16],
        "new_vaccinations": [0,0,0,0,0,0,0],
        "people_fully_vaccinated": [0,0,0,0,0,0,0],
    })
    return df

def load_covid(country="United States"):
    path = DATA_DIR / "covid" / "owid-covid-data.csv"
    if not path.exists():
        df = _fallback_df()
    else:
        df = pd.read_csv(path, usecols=[
            "location","date","new_cases","new_deaths",
            "new_vaccinations","people_fully_vaccinated"
        ])
    df = df[df["location"] == country].copy()
    df["date"] = pd.to_datetime(df["date"])
    return df.sort_values("date").reset_index(drop=True)
