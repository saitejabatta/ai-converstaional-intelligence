from fastapi import FastAPI
from backend.app.api.meeting_routes import router as meeting_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Agentic AI Meeting Intelligence Platform",
    version="1.0.0"
)

app.include_router(meeting_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)