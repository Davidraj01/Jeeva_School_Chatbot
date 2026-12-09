# Jeeva Buddy AI Agent Widget

Complete FastAPI + HTML/CSS/JS chatbot widget, Groq API backend and website embed script.

1. Put the official school logo at `static/assets/jeeva-logo.png` (the widget uses a fallback ✦ if absent).
2. Copy `.env.example` to `.env`; add your Groq API key. Never put the key in frontend JS or commit `.env`.
3. In PowerShell, from the folder containing `main.py`:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8002
```
4. Open http://127.0.0.1:8002 ; API docs http://127.0.0.1:8002/docs
5. Update verified school facts in `data/school_knowledge.json`.
6. After deploying to HTTPS, add this to the school website, replacing YOUR-HOST:
```html
<script src="https://YOUR-HOST/static/embed.js" data-chat-url="https://YOUR-HOST"></script>
```
For production set `ALLOWED_ORIGINS` to the school site origin. Localhost will not work as a public embed host.
