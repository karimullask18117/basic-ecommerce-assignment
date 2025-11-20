# Copilot Instructions for Basic Ecommerce Assignment

This file gives concise, actionable guidance for AI coding agents working in this repository.

1) Big picture
- Frontend: Next.js + TypeScript + Tailwind in `frontend/`. Renders product list (`pages/index.tsx`) and a small checkout flow (`components/CheckoutForm.tsx`).
- Backend: FastAPI in `backend/` (single-file `main.py`) using `sqlmodel` with a SQLite DB file `database.db`. Backend exposes `/products`, `/send-otp`, `/verify-otp`, `/orders`.
- Data flow: Frontend calls Next API proxy `frontend/pages/api/products.ts` (reads `process.env.BACKEND_URL`) which forwards to backend `/products`. `CheckoutForm` calls backend endpoints directly using `NEXT_PUBLIC_BACKEND_URL`.

2) How to run (Windows PowerShell)
- Backend:
  - `python -m venv .venv`
  - `.\.venv\Scripts\Activate.ps1`
  - `pip install -r requirements.txt`
  - `uvicorn main:app --reload --port 8000`
- Frontend:
  - `cd frontend`
  - `npm install`
  - `npm run dev` (serves on port 3000)

3) Important environment variables
- Backend: `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `SMTP_FROM` (email sends); `BACKEND_URL` may be used by frontend proxy.
- Frontend: `NEXT_PUBLIC_BACKEND_URL` (used by `components/CheckoutForm.tsx`). `frontend/pages/api/products.ts` uses `process.env.BACKEND_URL` as a proxy target.

4) API contracts & examples (refer to `backend/main.py`)
- GET /products -> list of Product objects (fields: `id`, `name`, `description`, `price`, `sku`, `image`). Example frontend usage: `axios.get('/api/products')` in `pages/index.tsx`.
- POST /send-otp {email} -> {ok:true}. OTPs are stored in-memory `otps` and logged to console when SMTP not configured. Use this to test flows without SMTP.
- POST /verify-otp {email, otp} -> {ok:true} or 400. `CheckoutForm` uses this then posts to `/orders`.
- POST /orders {email, items, total} -> {id: <order_id>}. `items` are objects `{product_id, qty}` and `total` is a number.

5) Project-specific conventions & patterns
- Minimal, explicit types: backend uses Pydantic/SQLModel models in `main.py`; frontend uses `any` for rapid scaffolding. Prefer updating frontend types when adding features.
- Email behavior: the backend prints OTPs and order emails to console when `SMTP_HOST` is not set — tests and local dev should rely on console logs.
- Database seed: `on_startup()` in `backend/main.py` seeds products if DB is empty. The DB file is `database.db` in backend working directory.
- Proxy mismatch: `pages/api/products.ts` reads `process.env.BACKEND_URL` while `CheckoutForm` reads `NEXT_PUBLIC_BACKEND_URL`. Keep both in sync when changing environment naming.

6) Typical edit patterns for agents
- When adding backend endpoints, update `frontend/pages/api/*` proxy routes or `components/CheckoutForm.tsx` to use the new path.
- When modifying Product shape, update `ProductCard.tsx` (`product.name`, `product.price`, `product.sku`, `product.image`) and `pages/index.tsx` mapping.
- If adding persistent OTPs or auth, replace in-memory `otps` dict in `backend/main.py` with a DB-backed table and migrate seed logic.

7) Tests & debugging tips
- Local quick-test: run backend, open frontend at `http://localhost:3000`, use the checkout form. Check backend console for OTP and order email content when SMTP not configured.
- FastAPI debugging: use `uvicorn`'s `--reload` and check stack traces in terminal. DB is a simple file — inspect it with `sqlite3` if needed.

8) Files to reference for concrete examples
- `backend/main.py` — endpoint implementations and models
- `backend/requirements.txt` — backend dependencies
- `frontend/pages/api/products.ts` — API proxy pattern
- `frontend/components/CheckoutForm.tsx` — OTP flow and order placement logic
- `frontend/components/ProductCard.tsx` and `frontend/pages/index.tsx` — product rendering patterns

If anything above is unclear or you want more detail (e.g., explicit type definitions to add, sample unit tests, or adding CI steps), tell me which area to expand and I will iterate.
