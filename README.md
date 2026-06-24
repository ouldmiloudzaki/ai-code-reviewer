# AI Code Reviewer 🔍

Paste your code and get an instant **AI-powered review** — bugs, security
issues, performance problems, and improvement suggestions, ranked by severity
with a code-quality score.

Built with a **FastAPI** backend that sends code to a **Groq**-hosted LLM and
returns a structured review, rendered in a clean, dependency-free dashboard.

## Features

- **Instant review** — paste code, get findings in seconds.
- **Severity ranking** — critical / warning / suggestion, color-coded.
- **Quality score** — 0–100 overall assessment with a short summary.
- **Language auto-detection** (or pick one manually).
- **Demo mode** — runs with sample output even without an API key, so you can
  try the UI immediately.
- **Zero frontend dependencies** — a single self-contained HTML file (vanilla
  JS), no CDNs or build step.

## Tech stack

| Layer    | Tech                                  |
|----------|---------------------------------------|
| Backend  | Python, FastAPI                       |
| AI / LLM | Groq (Llama 3.3 70B), JSON mode       |
| Frontend | Vanilla JS, HTML/CSS (zero deps)      |

## Run it

### Quick start (Windows)

```powershell
./start.ps1
```

Then open **http://127.0.0.1:8000**.

### Add your Groq key (for real reviews)

1. Get a free key at https://console.groq.com/keys
2. Copy `backend/.env.example` to `backend/.env`
3. Set `GROQ_API_KEY=your_key_here`
4. Restart the server.

Without a key the app runs in **demo mode** (sample output).

### Manual

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
uvicorn app:app --reload
```

## How it works

1. The frontend POSTs your code to `/api/review`.
2. The backend prompts the Groq LLM to return a strict JSON review
   (`backend/reviewer.py`), using the model's JSON-output mode.
3. The response — score, summary, and findings — is rendered with color-coded
   severity badges.

---

Built by **Zakaria Ould Miloud** — Master 2 Computer Science (AI & IoT).
