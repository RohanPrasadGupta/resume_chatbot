# main.py
import os
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from rag import ask

load_dotenv()

# ── Rate limiter ──────────────────────────────────────────────────
limiter = Limiter(key_func=get_remote_address)

# ── App ───────────────────────────────────────────────────────────
app = FastAPI(title="Rohan's CV Chatbot API")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# ── CORS ──────────────────────────────────────────────────────────
origins = [
    "http://localhost:3000",
    "https://rohanpdgupta-portfolio.netlify.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)

# ── Request / Response models ─────────────────────────────────────
class AskRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    answer: str
    sources: list[str]
    chunks_retrieved: int

# ── Endpoints ─────────────────────────────────────────────────────
@app.get("/health")
async def health():
    return {"status": "ok", "service": "rohan-cv-bot"}

@app.post("/ask", response_model=AskResponse)
@limiter.limit("10/hour")
async def ask_endpoint(request: Request, body: AskRequest):
    if not body.question or len(body.question.strip()) < 3:
        raise HTTPException(status_code=400, detail="Question too short")
    if len(body.question) > 500:
        raise HTTPException(status_code=400, detail="Question too long")

    result = ask(body.question.strip())
    return AskResponse(**result)
    