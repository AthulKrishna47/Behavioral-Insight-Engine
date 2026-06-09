def generate_insight(result):

    if result is None:
        return None

    return (
        f"\n"
        f"Insight: {result['insight']}\n"
        f"Evidence:\n"
        f"Average changed from "
        f"{result['before']} "
        f"to "
        f"{result['after']}.\n"
        f"Percent Change: "
        f"{result['change']}%\n"
    )