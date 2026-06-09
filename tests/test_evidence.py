import pandas as pd
from src.evidence import explain_anomaly


def test_low_activity_detected():

    row = pd.Series({
        "steps": 4000,
        "sleep_hours": 7,
        "screen_time_hours": 5,
        "deep_work_hours": 3,
        "exercise_minutes": 30
    })

    reasons = explain_anomaly(row)

    assert "low activity (4000 steps)" in reasons


def test_no_rule_matches():

    row = pd.Series({
        "steps": 8000,
        "sleep_hours": 7,
        "screen_time_hours": 5,
        "deep_work_hours": 3,
        "exercise_minutes": 30
    })

    reasons = explain_anomaly(row)

    assert len(reasons) > 0