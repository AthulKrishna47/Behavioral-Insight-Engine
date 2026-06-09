import pandas as pd
from src.evidence_sufficiency import has_sufficient_evidence


def test_sufficient_data():

    df = pd.DataFrame({
        "steps": range(20)
    })

    assert has_sufficient_evidence(df)


def test_insufficient_data():

    df = pd.DataFrame({
        "steps": range(5)
    })

    assert not has_sufficient_evidence(df)