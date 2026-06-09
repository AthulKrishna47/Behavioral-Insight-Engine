import pandas as pd
from src.patterns import compare_metric


def test_exercise_improved():

    df = pd.DataFrame({
        "exercise_7d_avg": [
            20, 20, 20, 20, 20, 20, 20,
            40, 40, 40, 40, 40, 40, 40
        ]
    })

    result = compare_metric(
        df,
        "exercise_7d_avg",
        "Exercise",
        True
    )

    assert result["insight"] == "Exercise improved."


def test_small_change_returns_none():

    df = pd.DataFrame({
        "exercise_7d_avg": [
            20,20,20,20,20,20,20,
            20.8,20.8,20.8,20.8,20.8,20.8,20.8
        ]
    })

    result = compare_metric(
        df,
        "exercise_7d_avg",
        "Exercise",
        True
    )

    assert result is None