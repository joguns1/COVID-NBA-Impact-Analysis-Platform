import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

def _fallback_games():
    # minimal game log sample
    df = pd.DataFrame({
        "date": pd.date_range("2020-07-01", periods=7, freq="D"),
        "team": ["LAL"]*7,
        "opp":  ["LAC","BOS","MIA","MIL","HOU","DAL","DEN"],
        "pts_for": [100, 95, 104, 98, 110, 92, 105],
        "pts_against": [98, 99, 101, 102, 108, 94, 107],
        "players_out": [0, 1, 2, 1, 0, 1, 2]
    })
    return df

def load_team_game_log(team_abbr="LAL", season=2020):
    path = DATA_DIR / "nba" / f"{team_abbr}_{season}_games.csv"
    if not path.exists():
        df = _fallback_games()
    else:
        df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    return df.sort_values("date").reset_index(drop=True)
