from transformers import pipeline
import torch

# GPU if available
device = 0 if torch.cuda.is_available() else -1

sentiment_classifier = pipeline(
    task="sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest",
    device=device
)


def analyze_sentiment(text: str):

    if not text.strip():

        return {
            "label": "neutral",
            "score": 0.0
        }

    result = sentiment_classifier(text[:512])[0]

    return {
        "label": result["label"],
        "score": round(float(result["score"]), 4)
    }