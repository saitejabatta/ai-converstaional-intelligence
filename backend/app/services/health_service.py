from backend.app.services.chunking_service import chunk_transcript
from backend.app.services.emotion_service import analyze_emotion
from backend.app.services.sentiment_service import analyze_sentiment


def analyze_meeting(transcript: str):

    chunks = chunk_transcript(transcript)

    chunk_results = []

    negative_chunks = 0
    positive_chunks = 0

    emotion_counter = {}

    for chunk in chunks:

        text = chunk["text"]

        emotion_result = analyze_emotion(text)
        sentiment_result = analyze_sentiment(text)

        emotion = emotion_result["top_emotion"]
        sentiment = sentiment_result["label"].lower()

        # Count emotions
        emotion_counter[emotion] = (
            emotion_counter.get(emotion, 0) + 1
        )

        # Track sentiment balance
        if "negative" in sentiment:
            negative_chunks += 1

        elif "positive" in sentiment:
            positive_chunks += 1

        chunk_results.append({
            "chunk_id": chunk["chunk_id"],
            "emotion": emotion,
            "sentiment": sentiment
        })

    # Dominant emotion
    dominant_emotion = max(
        emotion_counter,
        key=emotion_counter.get
    )

    # Health score calculation
    health_score = 100

    health_score -= negative_chunks * 10
    health_score += positive_chunks * 5

    health_score = max(0, min(100, health_score))

    # Risk level
    if health_score >= 75:
        risk_level = "low"

    elif health_score >= 50:
        risk_level = "medium"

    else:
        risk_level = "high"

    return {
        "meeting_health": health_score,
        "risk_level": risk_level,
        "dominant_emotion": dominant_emotion,
        "negative_chunks": negative_chunks,
        "positive_chunks": positive_chunks,
        "chunk_analysis": chunk_results
    }