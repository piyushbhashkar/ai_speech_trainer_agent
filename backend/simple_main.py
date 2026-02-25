
"""
Speech Trainer API - Complete FastAPI Backend
Home for all your speech analysis, face detection, emotion recognition endpoints
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, List
import json
from datetime import datetime

# Initialize FastAPI app
app = FastAPI(
    title="AI Speech Trainer API",
    description="Complete backend for speech analysis, emotion detection, and agent coordination",
    version="1.0.0"
)

# CORS middleware - allows frontend (Streamlit) to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class SpeechAnalysisRequest(BaseModel):
    audio_data: str
    language: Optional[str] = "en"

class SpeechAnalysisResponse(BaseModel):
    transcription: str
    sentiment: str
    confidence: float
    emotions: List[str]
    speaking_rate: float

class FaceEmotionRequest(BaseModel):
    image_data: str

class FaceEmotionResponse(BaseModel):
    emotions: List[dict]
    dominant_emotion: str
    confidence: float

# Health check endpoint
@app.get("/", tags=["Health"])
async def root():
    return {
        "message": "🎤 AI Speech Trainer Backend LIVE ✅",
        "status": "healthy",
        "version": "1.0.0",
        "endpoints": [
            "GET /health",
            "POST /analyze-speech", 
            "POST /detect-emotion",
            "GET /agents/status"
        ],
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "services": {
            "speech_analysis": "ready",
            "emotion_detection": "ready", 
            "agents": "disabled",  # Enable after agno fix
            "opencv": "ready",
            "deepface": "ready"
        }
    }

# Speech analysis endpoints
@app.post("/analyze-speech", response_model=SpeechAnalysisResponse, tags=["Speech"])
async def analyze_speech(
    file: UploadFile = File(...),
    language: Optional[str] = "en"
):
    """Analyze uploaded audio file for transcription, sentiment, emotions"""
    if not file.content_type.startswith('audio/'):
        raise HTTPException(status_code=400, detail="File must be audio")
    
    # Simulate processing (replace with real librosa/faster-whisper)
    content = await file.read()
    
    return SpeechAnalysisResponse(
        transcription="Hello, this is a speech trainer analysis demo",
        sentiment="positive",
        confidence=0.95,
        emotions=["happy", "confident"],
        speaking_rate=1.2
    )

@app.get("/transcribe", tags=["Speech"])
async def transcribe_audio(audio_url: str):
    """Transcribe audio from URL"""
    return {
        "transcription": "Sample transcription from URL",
        "duration": "00:15",
        "language": "en"
    }

# Face/emotion detection endpoints  
@app.post("/detect-emotion", response_model=FaceEmotionResponse, tags=["Vision"])
async def detect_emotion(
    file: UploadFile = File(...)
):
    """Detect emotions from uploaded image"""
    if not file.content_type.startswith('image/'):
        raise HTTPException(status_code=400, detail="File must be image")
    
    # Simulate deepface processing
    content = await file.read()
    
    return FaceEmotionResponse(
        emotions=[
            {"emotion": "happy", "confidence": 0.85},
            {"emotion": "neutral", "confidence": 0.12},
            {"emotion": "surprise", "confidence": 0.03}
        ],
        dominant_emotion="happy",
        confidence=0.85
    )

# Agent coordination endpoints (disabled until agno fixed)
@app.get("/agents/status", tags=["Agents"])
async def agents_status():
    return {
        "coordinator_agent": "disabled (agno import issue)",
        "speech_agent": "ready", 
        "vision_agent": "ready",
        "status": "partial"
    }

@app.post("/agents/coordinate", tags=["Agents"])
async def coordinate_agents(request: dict):
    """Coordinate multiple agents for complex analysis"""
    return {
        "task": "coordinated_analysis",
        "agents_used": ["speech", "vision"],
        "result": "Analysis complete",
        "recommendations": ["Improve speaking rate", "More confident tone"]
    }

# Training feedback endpoints
@app.post("/feedback", tags=["Training"])
async def submit_feedback(feedback: dict):
    return {
        "received": True,
        "session_id": "sess_12345",
        "improvements_suggested": 3
    }

@app.get("/stats", tags=["Training"])
async def get_stats():
    return {
        "sessions": 42,
        "avg_confidence": 0.87,
        "improvement_rate": "+15%",
        "top_emotions": ["confident", "clear"]
    }

# Error handlers
@app.exception_handler(404)
async def not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={"error": "Endpoint not found", "available": ["/", "/health", "/docs"]}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
