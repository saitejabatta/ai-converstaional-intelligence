from app.database.database import engine
from app.models.meeting_model import Base

Base.metadata.create_all(bind=engine)

print("Database tables created successfully.")