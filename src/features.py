import pandas as pd


def create_features(df):

    # 7-day rolling averages

    df["steps_7d_avg"] = (
        df.groupby("user_id")["steps"]
        .transform(
            lambda x: x.rolling(
                window=7,
                min_periods=1
            ).mean()
        )
    )

    df["sleep_7d_avg"] = (
        df.groupby("user_id")["sleep_hours"]
        .transform(
            lambda x: x.rolling(
                window=7,
                min_periods=1
            ).mean()
        )
    )

    df["screen_7d_avg"] = (
        df.groupby("user_id")["screen_time_hours"]
        .transform(
            lambda x: x.rolling(
                window=7,
                min_periods=1
            ).mean()
        )
    )

    df["deepwork_7d_avg"] = (
        df.groupby("user_id")["deep_work_hours"]
        .transform(
            lambda x: x.rolling(
                window=7,
                min_periods=1
            ).mean()
        )
    )

    df["exercise_7d_avg"] = (
        df.groupby("user_id")["exercise_minutes"]
        .transform(
            lambda x: x.rolling(
                window=7,
                min_periods=1
            ).mean()
        )
    )

    return df