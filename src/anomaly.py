from sklearn.ensemble import IsolationForest


def detect_anomalies(df):

    features = [

        "steps",
        "sleep_hours",
        "screen_time_hours",
        "deep_work_hours",
        "exercise_minutes"

    ]

    model = IsolationForest(

        contamination=0.05,
        random_state=42

    )

    df["anomaly"] = model.fit_predict(
        df[features]
    )

    anomalies = df[
        df["anomaly"] == -1
    ]

    return anomalies