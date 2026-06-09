from src.confidence import anomaly_confidence


def test_single_reason():
    reasons = ["low activity"]
    assert anomaly_confidence(reasons) == 0.6


def test_three_reasons():
    reasons = [
        "low activity",
        "low sleep",
        "high screen time"
    ]
    assert anomaly_confidence(reasons) == 0.8


def test_max_confidence():
    reasons = [
        "r1", "r2", "r3", "r4", "r5"
    ]
    assert anomaly_confidence(reasons) == 0.95