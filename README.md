# Portfolio Project

This repository contains a premium portfolio site with a FastAPI backend and a Vite React frontend.

## Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env
python seed.py
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```

## Notes

- The project is intentionally scaffolded in phases.
- Phase 1 establishes the architecture, models, auth foundations, and settings API.
