import os, json, logging
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from openai import OpenAI

logger = logging.getLogger("jeeva_buddy")
BASE = Path(__file__).resolve().parent
load_dotenv(BASE / ".env")
app = FastAPI(title="Jeeva Buddy AI")
origins = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "*").split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins or ["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")


class Msg(BaseModel):
    role: str
    content: str = Field(min_length=1, max_length=4000)


class Request(BaseModel):
    messages: list[Msg] = Field(min_length=1, max_length=30)


@app.get("/")
def home():
    return FileResponse(BASE / "static" / "widget.html")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/chat")
def chat(req: Request):
    key = os.getenv("GROQ_API_KEY", "").strip().strip("\"'")
    if key.startswith("GROQ_API_KEY="):
        key = key.split("=", 1)[1].strip()
    if not key or key == "your_groq_api_key_here":
        raise HTTPException(503, "Add your GROQ_API_KEY to .env")
    try:
        facts = json.loads((BASE / "data" / "school_knowledge.json").read_text(encoding="utf-8"))
        base_url = os.getenv("GROQ_BASE_URL", "").strip() or "https://api.groq.com/openai/v1"
        model = os.getenv("GROQ_MODEL", "").strip() or "llama-3.3-70b-versatile"
        client = OpenAI(api_key=key, base_url=base_url, timeout=25.0)
        msgs = [{
            "role": "system",
            "content": (
                "You are Jeeva Buddy, a helpful school AI agent for Jeeva Matric Hr. Sec. School, Arakkonam. "
                "Use only these verified facts: " + json.dumps(facts, ensure_ascii=False) + ". "
                "Never invent fees, dates, policies or phone numbers. If unknown, advise contacting the school office. "
                "Do not claim to perform actions you cannot do. Keep replies warm and concise."
            ),
        }]
        msgs += [{"role": m.role, "content": m.content} for m in req.messages if m.role in ("user", "assistant")]
        r = client.chat.completions.create(model=model, messages=msgs, max_tokens=700, temperature=0.65)
        reply = (r.choices[0].message.content or "").strip() if r.choices else ""
        return {"reply": reply or "How else can I help?"}
    except HTTPException:
        raise
    except Exception as exc:
        cause = type(exc.__cause__).__name__ if exc.__cause__ else ""
        logger.exception("Groq call failed (%s / %s)", type(exc).__name__, cause)
        detail = f"AI service error: {type(exc).__name__}" + (f" ({cause})" if cause else "") + f" - {str(exc)[:180]}"
        raise HTTPException(502, detail)
