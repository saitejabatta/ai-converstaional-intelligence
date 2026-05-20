'''from faster_whisper import WhisperModel
from pathlib import Path

# Load model once globally
model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)


def transcribe_audio(audio_path: str):
    """
    Transcribe audio using Faster-Whisper
    """

    if not Path(audio_path).exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    segments, info = model.transcribe(audio_path)

    transcript = ""
    segment_data = []

    for segment in segments:
        transcript += segment.text + " "

        segment_data.append({
            "start": segment.start,
            "end": segment.end,
            "text": segment.text
        })

    return {
        "language": info.language,
        "duration": info.duration,
        "transcript": transcript.strip(),
        "segments": segment_data
    }'''

import os
from pathlib import Path
from dotenv import load_dotenv
from deepgram import DeepgramClient

# Explicitly load backend/.env
env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path)

DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")

# Initialize Deepgram client
client = DeepgramClient(api_key=DEEPGRAM_API_KEY)


def transcribe_audio(audio_path: str):

    with open(audio_path, "rb") as audio_file:

        response = client.listen.v1.media.transcribe_file(
            request=audio_file.read(),
            model="nova-3",
            smart_format=True,
            punctuate=True,
            diarize=True,
            language="en"
        )

    transcript = (
        response.results.channels[0]
        .alternatives[0]
        .transcript
    )

    return {
        "transcript": transcript,
        "full_response": response
    }