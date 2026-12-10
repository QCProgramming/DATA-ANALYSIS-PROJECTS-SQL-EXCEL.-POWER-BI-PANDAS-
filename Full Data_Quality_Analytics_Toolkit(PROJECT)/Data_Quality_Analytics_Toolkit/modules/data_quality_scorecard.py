def quality_scorecard(
    health_score
):

    print("\n" + "=" * 30)

    print(
        "DATA QUALITY SCORECARD"
    )

    print("=" * 30)

    print(
        f"Overall Score: "
        f"{health_score:.2f}/100"
    )

    if health_score >= 90:

        print("Status: Excellent")

    elif health_score >= 75:

        print("Status: Good")

    elif health_score >= 50:

        print("Status: Warning")

    else:

        print("Status: Critical")