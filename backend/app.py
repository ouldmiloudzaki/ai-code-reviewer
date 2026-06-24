"""AI Code Reviewer — FastAPI backend.

Exposes a /api/review endpoint that runs the LLM-powered review, and serves the
self-contained dashboard from ../frontend.

Run:  uvicorn app:app --reload   (from the backend/ folder)
"""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent / ".env")
except Exception:
    pass

from reviewer import review_code

app = FastAPI(title="AI Code Reviewer")
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"


class ReviewRequest(BaseModel):
    code: str
    language: str = "auto"


@app.get("/api/health")
async def health() -> dict:
    import os
    return {"status": "ok", "ai_enabled": bool(os.getenv("GROQ_API_KEY"))}


@app.post("/api/review")
async def review(req: ReviewRequest) -> dict:
    try:
        return review_code(req.code, req.language)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:  # surface provider/parse errors cleanly to the UI
        raise HTTPException(status_code=502, detail=f"Review failed: {exc}")


@app.get("/")
async def index() -> FileResponse:
    return FileResponse(FRONTEND_DIR / "index.html")


if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")
