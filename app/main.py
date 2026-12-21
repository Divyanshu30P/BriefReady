from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from app.analyzer import analyze_request

HERE = Path(__file__).resolve().parent
app = FastAPI(title="BriefReady API", version="1.0.0",
              description="Turn vague project requests into structured briefs.")
app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")

class AnalyzePayload(BaseModel):
    request_text: str = Field(min_length=10, max_length=12000)

@app.get("/")
def home():
    return FileResponse(HERE / "static" / "index.html")

@app.get("/health")
def health():
    return {"status": "ok", "service": "BriefReady"}

@app.post("/api/analyze")
def analyze(payload: AnalyzePayload):
    return analyze_request(payload.request_text)
