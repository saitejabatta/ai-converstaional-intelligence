from fastapi import APIRouter, UploadFile, File
import tempfile
import shutil

from backend.app.services.transcription_service import transcribe_audio
from backend.app.services.health_service import analyze_meeting
from backend.app.services.insight_service import generate_meeting_insights
from backend.app.services.summary_service import generate_meeting_summary
from sqlalchemy.orm import Session
from fastapi import Depends
from fastapi import HTTPException

from backend.app.database.database import get_db
from backend.app.models.meeting_model import Meeting

router = APIRouter()


@router.post("/analyze-meeting")
async def analyze_meeting_api(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    # Save uploaded audio temporarily
    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp3"
    ) as temp_audio:

        shutil.copyfileobj(file.file, temp_audio)

        temp_path = temp_audio.name

    # Transcribe audio
    transcription_result = transcribe_audio(temp_path)

    transcript = transcription_result["transcript"]

    # Analyze meeting
    meeting_result = analyze_meeting(transcript)

    summary = generate_meeting_summary(transcript)

    insights = generate_meeting_insights(meeting_result)

    # Save meeting to database
    new_meeting = Meeting(
        transcript=transcript,
        meeting_health=meeting_result["meeting_health"],
        risk_level=meeting_result["risk_level"],
        dominant_emotion=meeting_result["dominant_emotion"],
        summary=summary
    )

    db.add(new_meeting)

    db.commit()

    db.refresh(new_meeting)

    return {
        "transcript": transcript,
        "meeting_summary": summary,
        "analysis": meeting_result,
        "insights": insights
    }

@router.get("/meetings")
def get_all_meetings(
    db: Session = Depends(get_db)
):

    meetings = db.query(Meeting).all()

    return meetings

@router.get("/meeting/{meeting_id}")
def get_meeting(
    meeting_id: int,
    db: Session = Depends(get_db)
):

    meeting = (
        db.query(Meeting)
        .filter(Meeting.id == meeting_id)
        .first()
    )

    if not meeting:

        raise HTTPException(
            status_code=404,
            detail="Meeting not found"
        )

    return meeting


@router.delete("/meeting/{meeting_id}")
def delete_meeting(
    meeting_id: int,
    db: Session = Depends(get_db)
):

    meeting = (
        db.query(Meeting)
        .filter(Meeting.id == meeting_id)
        .first()
    )

    if not meeting:

        raise HTTPException(
            status_code=404,
            detail="Meeting not found"
        )

    db.delete(meeting)

    db.commit()

    return {
        "message": f"Meeting {meeting_id} deleted successfully"
    }

