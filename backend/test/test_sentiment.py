from app.services.sentiment_service import analyze_sentiment

sample_text = """
The release process has been going on smoothly,
but the team is not happy with where we are right now.
"""

result = analyze_sentiment(sample_text)

print("\nSENTIMENT RESULT:\n")
print(result)