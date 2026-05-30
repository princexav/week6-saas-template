# Week 6 SaaS Template

This is the starter repository for Week 6 of the Agentic AI Bootcamp. It gives students a deployable product shell with a React frontend, FastAPI backend, Supabase Auth placeholders, Stripe billing placeholders, and a clean place to plug in the Week 5 capstone agent.

The goal is not to hide the architecture. The goal is to give students a stable production path so the class can focus on auth, billing, deployment, design, and safety hooks.

## What Students Build This Week

- Apply one intentional design direction to the UI.
- Connect Supabase Auth with email/password and Google OAuth.
- Add user-specific query history in Supabase.
- Wire the Week 5 Python agent into `backend/app/agent/run_agent.py`.
- Create Stripe Checkout for a Free and Pro tier.
- Deploy the app to Vercel.
- Add production safety hooks in `.claude/hooks/`.

## Quick Start

```bash
cp .env.example .env
cd frontend
npm install
npm run dev
```

In a second terminal:

```bash
pip install -r requirements.txt
uvicorn backend.app.main:app --reload --port 8000
```

The frontend runs on `http://localhost:5173`.
The backend runs on `http://localhost:8000`.

## Required Configuration

Fill in every value in `.env.example` before production deployment. Vite frontend variables must also be added in Vercel because the frontend build reads them at build time.

## Deployment

This repository includes a Vercel configuration for a static Vite frontend and Python serverless API entrypoint.

```bash
vercel --prod
```

After deployment, run the smoke test in `CLAUDE.md` before calling the product live.

## Student Rule

Do not rewrite the template from scratch. Read `CLAUDE.md`, identify the TODO zones, and change only the parts needed to connect your capstone.
# week6-saas-template
