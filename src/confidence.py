def anomaly_confidence(reasons):

    score = 0.5 + (0.1 * len(reasons))

    return round(
        min(score, 0.95),
        2
    )