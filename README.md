# Basic Ecommerce Assignment (Scaffold)

This zip contains a minimal fullstack scaffold for the assignment:

- frontend/: Next.js + TypeScript + Tailwind (minimal)
  - pages/index.tsx shows product list and checkout form
  - components/CheckoutForm.tsx implements email-based OTP flow and places an order

- backend/: FastAPI + SQLite
  - main.py exposes /products, /send-otp, /verify-otp, /orders
  - Orders trigger an email send (uses SMTP env vars if configured; otherwise logs to console)

How to run:
- Backend: python -m venv .venv && .venv/bin/pip install -r requirements.txt && uvicorn main:app --reload --port 8000
- Frontend: cd frontend && npm install && npm run dev
- Configure NEXT_PUBLIC_BACKEND_URL to point to backend (e.g. http://localhost:8000) or run Next API proxy is set to call localhost:8000 by default.

Notes:
- This is a scaffold to complete and refine to match the Figma pixel-perfect UI.
- To enable real emails, set SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, and SMTP_FROM environment variables for the backend.

Deployment
 - Docker: a `backend/Dockerfile` is included to containerize the FastAPI app.
 - GitHub Actions: workflow `.github/workflows/deploy-to-render.yml` will build and push a Docker image to GitHub Container Registry on `main` pushes. It will also trigger a Render deploy if you add the following repository secrets:
   - `RENDER_API_KEY` — your Render API key
   - `RENDER_SERVICE_ID` — the Render service id to deploy
 - If you prefer Render UI: connect the GitHub repo to Render, select `backend/Dockerfile` as the build, and Render will provide a public URL (e.g. `https://<service>.onrender.com`).


