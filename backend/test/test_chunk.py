from app.services.transcription_service import transcribe_audio
from app.services.chunking_service import chunk_transcript

audio_path = "/Users/saiteja/Desktop/meeting-intelligence-platform/uploads/Call with Jagarlamudi, and 2 others-20260501_214841-Meeting Recording.mp4"

# Transcribe
result = transcribe_audio(audio_path)

transcript = result["transcript"]

# Chunk transcript
chunks = chunk_transcript(transcript)

print("\nTOTAL CHUNKS:\n")
print(len(chunks))

print("\nFIRST CHUNK:\n")
print(chunks[0]["text"])