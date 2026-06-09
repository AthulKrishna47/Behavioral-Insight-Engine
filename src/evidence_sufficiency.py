def has_sufficient_evidence(df, min_days=14):
    """
    Determine whether enough data exists
    to generate reliable insights.
    """

    if len(df) < min_days:
        return False

    return True