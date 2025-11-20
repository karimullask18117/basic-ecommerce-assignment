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

Vercel (static frontend)
- The repository includes `vercel.json` configured to deploy the static frontend at `backend/static` using Vercel's `@vercel/static` builder. This will publish the static UI (the single-page HTML + JS) to a Vercel URL.
- Steps to deploy to Vercel (recommended for the static UI only):
  1. Go to https://vercel.com and sign in with GitHub.
  2. Import the repo `karimullask18117/basic-ecommerce-assignment`.
  3. In the Project Settings > General, set the **Output Directory** (if requested) to `backend/static` and leave **Build Command** empty. Vercel should detect `vercel.json` and use the static builder.
  4. Deploy — Vercel will give you a public URL like `https://<project>.vercel.app`.

Notes:
- Vercel is best for deploying the static frontend; the FastAPI backend (Python) is not a first-class long-running service on Vercel. For the backend use Render, Railway, or a container host (we included a `backend/Dockerfile` for that). If you deploy the backend elsewhere, set the `NEXT_PUBLIC_BACKEND_URL` or otherwise configure your frontend to call the API.



