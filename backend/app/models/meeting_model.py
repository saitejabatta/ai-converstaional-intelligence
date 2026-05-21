from sqlalchemy import Column, Integer, String, Text
from backend.app.database.database import Base



class Meeting(Base):

    __tablename__ = "meetings"

    id = Column(Integer, primary_key=True, index=True)

    transcript = Column(Text)

    meeting_health = Column(Integer)

    risk_level = Column(String)

    dominant_emotion = Column(String)

    summary = Column(Text)