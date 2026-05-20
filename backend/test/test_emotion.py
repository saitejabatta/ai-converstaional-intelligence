from app.services.emotion_service import analyze_emotion

sample_text = """
I am frustrated that the deployment keeps failing.
We have spent weeks fixing the same issue. You are the one at fault and I am sure you are not getting away with this.
"""

result = analyze_emotion(sample_text)

print("\nEMOTION RESULT:\n")
print(result)