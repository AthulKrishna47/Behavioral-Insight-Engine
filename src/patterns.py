def compare_metric(
    df,
    column,
    metric_name,
    higher_is_better=True
):

    first_week = df[column].head(7).mean()
    last_week = df[column].tail(7).mean()

    change = ((last_week - first_week)/ first_week) * 100

    # Ignore tiny changes
    if abs(change) < 5:
        return None

    if higher_is_better:

        if change > 0:
            insight = f"{metric_name} improved."
        else:
            insight = f"{metric_name} declined."

    else:

        if change > 0:
            insight = f"{metric_name} increased."
        else:
            insight = f"{metric_name} decreased."

    return {
        "metric": metric_name,
        "insight": insight,
        "before": round(first_week, 2),
        "after": round(last_week, 2),
        "change": round(change, 2)
    }