# Basic Ecommerce Backend (FastAPI)

## Run locally
1. Create virtualenv: python -m venv .venv
2. Activate and install: pip install -r requirements.txt
3. Run: uvicorn main:app --reload --port 8000

Environment variables:
- SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS : configure to enable real emails.
- BACKEND_URL : used by frontend to connect.

This backend uses SQLite (file: database.db) for simplicity.
