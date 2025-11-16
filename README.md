# Payment Gateway - Minimal Full Project (dev)

This repo contains a minimal payment gateway prototype:
- Backend: FastAPI (Python)
- Frontend: React (Vite)
- Docker Compose to run DB, backend and frontend

## Download & unzip (you already have this ZIP)

## How to run locally (simple dev, no Docker)
1. Backend:
   ```bash
   cd backend
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env   # edit and replace secrets (JWT_SECRET, WEBHOOK_SECRET)
   uvicorn app.main:app --reload --port 8000
   ```
2. Frontend (optional):
   ```bash
   cd frontend/web
   npm install
   npm run dev
   ```
   The frontend assumes the backend is available at `/api`. In production you should proxy or set correct base URL.

## How to configure Inter (pix / boleto)
1. Register your application / credentials at Inter (or provider of choice).
2. Fill the following env vars in backend/.env:
   - INTER_CLIENT_ID
   - INTER_CLIENT_SECRET
   - INTER_API_BASE (leave default unless changed)
   - INTER_ACCESS_TOKEN (for development, you can paste a token if issued)
3. Webhook security:
   - Set WEBHOOK_SECRET to a long random value. Configure Inter to call `https://yourdomain/webhook/inter` with a header `x-signature` that is HMAC-SHA256 of the body using that secret (or adapt to provider spec).
4. For cards use Stripe: set STRIPE_SECRET_KEY and use Stripe Elements on frontend (not implemented here, placeholder only).

## How to deploy to server
1. Copy code to server or Git repo.
2. Use Docker Compose: `docker-compose up --build -d`
3. Set env vars in `backend/.env` with production values (DATABASE_URL points to a managed Postgres)
4. Use a reverse proxy (nginx or traefik) with TLS (Let's Encrypt).
5. Open ports 80/443 and configure firewall to allow only necessary traffic.

## Important security notes (summary)
- Do not store raw card numbers. Use Stripe tokens or PSP tokens.
- Use HTTPS strictly. Use HSTS.
- Limit access to database, use least privileges.
- Regularly rotate keys and backups.
- Add monitoring and alerts (Sentry, Prometheus).

## Next steps I can help you with
- Make the Inter integration real (implement OAuth/token flows and real endpoints)
- Add Stripe payments with full flow and frontend elements
- Add admin dashboard with reconciliation and role-based access
- Add migrations (Alembic) and production Postgres config
- Harden security (rate limit, WAF, secrets manager)
