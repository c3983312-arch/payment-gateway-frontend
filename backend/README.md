# Payment Gateway (dev)

This is a minimal payment gateway backend (FastAPI) for development and testing.

## How to run locally (simple)
1. Copy `.env.example` to `.env` and fill values (or set ENV vars)
2. (Optional) create a Python virtualenv and install requirements:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Run the server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
4. Open http://localhost:8000/docs for API docs.

## Docker (recommended for production-like local)
We include a docker-compose at project root. Use `docker-compose up --build` to run backend, postgres (if configured) and frontend.
