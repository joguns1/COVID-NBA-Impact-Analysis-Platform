from services.covid import load_covid

def test_load_covid_basic():
    df = load_covid("United States")
    assert "date" in df.columns
    assert df["date"].is_monotonic_increasing
