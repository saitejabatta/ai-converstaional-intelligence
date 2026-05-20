from app.services.transcription_service import transcribe_audio

audio_path = "/Users/saiteja/Desktop/meeting-intelligence-platform/uploads/Call with Jagarlamudi, and 2 others-20260501_214841-Meeting Recording.mp4"

result = transcribe_audio(audio_path)

print(result["transcript"])