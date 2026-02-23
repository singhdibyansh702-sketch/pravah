# NaviMumbai House Price Predictor

This repository contains a training script, a FastAPI backend for serving predictions,
and a Next.js frontend. The backend is designed to be deployed on Render (Docker),
and the frontend on Vercel.

Quick steps:

- Train locally (writes `backend/models/model.pkl`):

```bash
python backend/train.py
```

- Run backend locally:

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- Run frontend locally:

```bash
cd frontend
npm install
npm run dev
```

Deployment notes:
- Backend: build and deploy `backend` with Docker on Render. Set the service port via `$PORT`.
- Frontend: deploy `frontend` to Vercel. Set `NEXT_PUBLIC_API_URL` to backend URL.
