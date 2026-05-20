from transformers import pipeline
import torch

# Use GPU if available
device = 0 if torch.cuda.is_available() else -1

emotion_classifier = pipeline(
    task="text-classification",
    model="SamLowe/roberta-base-go_emotions",
    top_k=3,
    device=device
)


def analyze_emotion(text: str):

    if not text.strip():

        return {
            "top_emotion": "neutral",
            "confidence": 0.0,
            "all_emotions": []
        }

    result = emotion_classifier(text[:512])

    top_result = result[0][0]

    return {
        "top_emotion": top_result["label"],
        "confidence": round(float(top_result["score"]), 4),
        "all_emotions": result[0]
    }