# BriefReady by ClearScope

Turns a vague client request into an editable project brief. Each point is marked
**Confirmed**, **Unclear** or **Missing**, with the client's own words as proof.

**Live product:** https://clearscope-briefready.onrender.com (click *Try a sample*)

## Features
- Paste a request and see it highlighted beside the points
- A quote check: a point with no matching quote is rejected
- Vague words are never marked Confirmed
- Missing decisions listed for website, app and design projects
- Editable points, brief, deliverables checklist and questions, with copy buttons
- Fixed rules still run if the AI is unavailable

## Stack
HTML, CSS, JavaScript · Python, FastAPI, Pydantic · Groq API (`openai/gpt-oss-120b`) · Render

## Run locally
```powershell
python -m pip install -r requirements.txt
$env:GROQ_API_KEY="your_key"
python -m uvicorn app:app --reload
```

## Tests
```powershell
python -m pip install pytest
python -m pytest
```

## Privacy
No accounts or database. Request text is not logged by the app. Phone numbers and emails are
hidden before the AI call, and Groq Zero Data Retention is enabled.

## AI use and external services
The code, tests and documents were largely written with Claude (Anthropic).
The running app uses the Groq API, Google Fonts, Render and cron-job.org.
