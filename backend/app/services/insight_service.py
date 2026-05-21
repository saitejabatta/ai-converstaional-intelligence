def generate_meeting_insights(analysis_result):

    insights = []

    health_score = analysis_result["meeting_health"]

    negative_chunks = analysis_result["negative_chunks"]

    positive_chunks = analysis_result["positive_chunks"]

    dominant_emotion = analysis_result["dominant_emotion"]

    risk_level = analysis_result["risk_level"]

    # Health insights
    if health_score < 50:

        insights.append(
            "Meeting health appears unstable with elevated operational or emotional risk."
        )

    elif health_score < 75:

        insights.append(
            "Meeting shows moderate stability but contains signs of tension or concern."
        )

    else:

        insights.append(
            "Meeting appears generally healthy with balanced conversational dynamics."
        )

    # Emotion insights
    if dominant_emotion in [
        "annoyance",
        "anger",
        "disappointment"
    ]:

        insights.append(
            "Negative emotional patterns suggest possible frustration or workflow pressure."
        )

    elif dominant_emotion in [
        "optimism",
        "approval",
        "gratitude"
    ]:

        insights.append(
            "Positive emotional indicators suggest collaborative or solution-focused discussions."
        )

    # Sentiment balance
    if negative_chunks > positive_chunks:

        insights.append(
            "Negative conversational segments outweighed positive segments during the meeting."
        )

    elif positive_chunks > negative_chunks:

        insights.append(
            "Positive conversational dynamics dominated most meeting segments."
        )

    # Risk insights
    if risk_level == "high":

        insights.append(
            "High-risk meeting patterns detected. Additional organizational attention may be required."
        )

    return insights