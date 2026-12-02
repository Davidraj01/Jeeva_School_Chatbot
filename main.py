import os,json,logging
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel,Field
from openai import OpenAI
BASE=Path(__file__).resolve().parent
load_dotenv(BASE/".env")
app=FastAPI(title="Jeeva Buddy AI")
app.add_middleware(CORSMiddleware,allow_origins=os.getenv("ALLOWED_ORIGINS","*").split(","),allow_methods=["*"],allow_headers=["*"])
app.mount("/static",StaticFiles(directory=BASE/"static"),name="static")
class Msg(BaseModel):
 role:str
 content:str=Field(min_length=1,max_length=4000)
class Request(BaseModel):
 messages:list[Msg]=Field(min_length=1,max_length=30)
@app.get("/")
def home(): return FileResponse(BASE/"static"/"widget.html")
@app.get("/health")
def health(): return {"status":"ok"}
@app.post("/api/chat")
def chat(req:Request):
 key=os.getenv("GROQ_API_KEY","").strip().strip("\"'")
 if key.startswith("GROQ_API_KEY="): key=key.split("=",1)[1].strip()
 if not key or key=="your_groq_api_key_here": raise HTTPException(503,"Add your GROQ_API_KEY to .env")
 try:
  facts=json.loads((BASE/"data"/"school_knowledge.json").read_text(encoding="utf-8"))
  client=OpenAI(api_key=key,base_url=os.getenv("GROQ_BASE_URL","https://api.groq.com/openai/v1"))
  msgs=[{"role":"system","content":"You are Jeeva Buddy, a helpful school AI agent for Jeeva Matric Hr. Sec. School, Arakkonam. Use only these verified facts: "+json.dumps(facts,ensure_ascii=False)+". Never invent fees, dates, policies or phone numbers. If unknown, advise contacting the school office. Do not claim to perform actions you cannot do. Keep replies warm and concise."}]
  msgs += [{"role":m.role,"content":m.content} for m in req.messages if m.role in ("user","assistant")]
  r=client.chat.completions.create(model=os.getenv("GROQ_MODEL","llama-3.3-70b-versatile"),messages=msgs,max_tokens=700,temperature=.65)
  return {"reply":r.choices[0].message.content or "How else can I help?"}
 except HTTPException: raise
 except Exception as e:
  logging.exception("Groq call failed")
  raise HTTPException(502,"AI service error: "+type(e).__name__+" - "+str(e)[:200])
