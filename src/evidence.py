def explain_anomaly(row):

    reasons = []

    if row["steps"] < 5000:
        reasons.append(
            f"low activity ({row['steps']} steps)"
        )

    if row["sleep_hours"] < 6:
        reasons.append(
            f"reduced sleep ({row['sleep_hours']} hours)"
        )

    if row["screen_time_hours"] > 7:
        reasons.append(
            f"high screen time ({row['screen_time_hours']} hours)"
        )

    if row["deep_work_hours"] < 1:
        reasons.append(
            f"very low deep work ({row['deep_work_hours']} hours)"
        )

    if row["exercise_minutes"] < 20:
        reasons.append(
            f"low exercise ({row['exercise_minutes']} min)"
        )

    if len(reasons) == 0:
        reasons.append(
            "unusual combination of behavioral metrics detected by the anomaly model"
        )

    return reasons