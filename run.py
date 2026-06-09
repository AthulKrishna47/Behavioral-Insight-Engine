from src.loaders import load_data
from src.preprocess import preprocess
from src.features import create_features
from src.patterns import compare_metric
from src.anomaly import detect_anomalies
from src.evidence import explain_anomaly
from src.confidence import anomaly_confidence
from src.evidence_sufficiency import has_sufficient_evidence


def pattern_analysis(df):

    metrics = [
        compare_metric(
            df,
            "steps_7d_avg",
            "Physical activity",
            True
        ),

        compare_metric(
            df,
            "sleep_7d_avg",
            "Sleep quality",
            True
        ),

        compare_metric(
            df,
            "screen_7d_avg",
            "Screen time",
            False
        ),

        compare_metric(
            df,
            "deepwork_7d_avg",
            "Deep work",
            True
        ),

        compare_metric(
            df,
            "exercise_7d_avg",
            "Exercise",
            True
        )
    ]

    return [m for m in metrics if m is not None]


def trend_confidence(percent_change):

    pct = abs(percent_change)

    if pct >= 25:
        return 0.95

    elif pct >= 15:
        return 0.85

    elif pct >= 10:
        return 0.75

    elif pct >= 5:
        return 0.65

    return 0.50


def print_pattern_report(patterns):

    print("\n" + "=" * 60)
    print("PATTERN DISCOVERY")
    print("=" * 60)

    if not patterns:
        print("\nNo strong behavioral patterns detected.")
        return

    for p in patterns:

        confidence = trend_confidence(
            p["change"]
        )

        print()

        print(f"Insight: {p['insight']}")

        print(
            f"Confidence: {confidence:.2f}"
        )

        print(
            f"Evidence: Average changed from "
            f"{p['before']} to {p['after']}."
        )

        print(
            f"Percent Change: {p['change']}%"
        )

        print("-" * 40)


def print_anomaly_report(anomalies):

    print("\n" + "=" * 60)
    print("ANOMALY DETECTION")
    print("=" * 60)

    if anomalies.empty:
        print("\nNo anomalies detected.")
        return

    for _, row in anomalies.iterrows():

        reasons = explain_anomaly(row)

        confidence = anomaly_confidence(
            reasons
        )

        print()

        print(
            f"Date: {row['date'].date()}"
        )

        print("Reason:")

        for reason in reasons:
            print(f"- {reason}")

        print(
            f"Model Confidence: {confidence:.2f}"
        )

        print("-" * 40)


def analyze_user(user_df):

    user_id = user_df["user_id"].iloc[0]

    print("\n")
    print("=" * 60)
    print(f"USER: {user_id}")
    print("=" * 60)

    if not has_sufficient_evidence(user_df):

        print(
            "\nABSTAINED"
        )

        print(
            "Reason: Insufficient evidence "
            "to generate reliable insights."
        )

        print(
            f"Available observations: "
            f"{len(user_df)}"
        )

        print("-" * 60)

        return

    patterns = pattern_analysis(
        user_df
    )

    print_pattern_report(
        patterns
    )

    anomalies = detect_anomalies(
        user_df
    )

    print_anomaly_report(
        anomalies
    )


def main():

    print("\nLoading Dataset...\n")

    df = load_data(
        "data/Chronis_TaskA_Synthetic_Behavioral_Data_v2-2.csv"
    )

    df = preprocess(df)

    df = create_features(df)

    print(
        "\nDataset Loaded Successfully!"
    )

    print(
        f"\nRows: {df.shape[0]}"
    )

    print(
        f"Columns: {df.shape[1]}"
    )

    users = df["user_id"].unique()

    print(
        f"\nUsers Found: {len(users)}"
    )

    print("\n" + "=" * 60)
    print("CHRONIS BEHAVIORAL INSIGHT REPORT")
    print("=" * 60)

    for user in users:

        user_df = (
            df[df["user_id"] == user]
            .copy()
            .reset_index(drop=True)
        )

        analyze_user(
            user_df
        )


if __name__ == "__main__":
    main()