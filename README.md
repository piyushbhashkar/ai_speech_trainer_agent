<!--  
python3.11 -m venv ai_speech
source ai_speech/bin/activate
pip install --upgrade pip setuptools wheel # Only for this step
pip install -r requirements.txt

Initilize the repo

git remote add origin https://github.com/piyushbhashkar/ai_speech_trainer_agent.git
git remote -v

How to run 

1st terminal
cd backend
uvicorn simple_main:app --host 0.0.0.0 --port 8000
2nd terminal
cd frontend
streamlit run Home.py

 



1. Root endpoint:
http://127.0.0.1:8000/ ✅ Working (you just hit it!)

2. Health check:
http://127.0.0.1:8000/health → {"status": "healthy"}

3. Interactive API Docs:
http://127.0.0.1:8000/docs → FastAPI Swagger UI (Try endpoints!)

4. Alternative docs:
http://127.0.0.1:8000/redoc

Simplified main.py

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Speech Trainer API")

# CORS for Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Speech Trainer Backend ✅ LIVE"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/analyze-speech")
async def analyze_speech(file: UploadFile = File(...)):
    return {
        "transcription": "Demo speech analysis",
        "sentiment": "positive", 
        "confidence": 0.95
    }

@app.post("/detect-emotion") 
async def detect_emotion(file: UploadFile = File(...)):
    return {
        "emotion": "happy",
        "confidence": 0.85
    }

@app.get("/docs")
async def docs():
    return {"docs": "http://127.0.0.1:8000/docs"}


-->




