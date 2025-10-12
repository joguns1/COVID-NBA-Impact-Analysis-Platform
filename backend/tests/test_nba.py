from services.nba import load_team_game_log

def test_load_nba_basic():
    df = load_team_game_log("LAL", 2020)
    assert {"date","team","opp","pts_for","pts_against"}.issubset(df.columns)
