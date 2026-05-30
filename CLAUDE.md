# Week 6 SaaS Template

You are working inside the Week 6 bootcamp SaaS template. This project is intentionally scaffolded so students can ship their capstone as a real product with auth, billing, deployment, and production safeguards.

## What Is Already Done

- Vercel deployment config for a Vite frontend and Python API.
- React routing for landing, auth, dashboard, and auth callback screens.
- Tailwind configured with deliberately plain starter styles.
- FastAPI backend with health, auth callback, agent query, checkout, and webhook routes.
- Supabase client helpers scaffolded.
- Stripe Checkout and webhook helpers scaffolded.
- Supabase migration for `user_profiles` and `user_queries`.
- All required environment variable names are documented in `.env.example`.

## What Students Need To Configure

1. Copy `.env.example` to `.env` and fill in all values.
2. Run the Supabase migration in `supabase/migrations/001_week6_schema.sql`.
3. Replace the placeholder agent in `backend/app/agent/run_agent.py` with the Week 5 capstone agent.
4. Connect the frontend dashboard to the real agent response shape if needed.
5. Create or reuse Stripe products and paste price IDs into `.env`.
6. Apply the chosen design variant to `frontend/src/`.
7. Deploy with Vercel and test the production URL.

## What Not To Touch First

- `vercel.json`: deployment routing is already configured.
- `api/index.py`: this is the Vercel serverless entrypoint.
- `backend/app/config.py`: add variables only when the feature genuinely needs them.
- `backend/app/auth/supabase_client.py`: use this helper rather than creating new Supabase clients in random files.
- `backend/app/billing/stripe_client.py`: keep Stripe object creation and webhook handling here.

## Architecture

```text
frontend/                  React + Vite app
frontend/src/lib/          Supabase browser client and API helper
backend/app/main.py        FastAPI route definitions
backend/app/auth/          Supabase server-side auth helpers
backend/app/billing/       Stripe Checkout and webhook helpers
backend/app/agent/         Week 5 capstone agent integration point
api/index.py               Vercel Python API entrypoint
supabase/migrations/       Database schema students apply before deploy
```

## First Prompt To Run

```text
Read CLAUDE.md and tell me what you understand about this project.
Then list the 5 things I need to configure before this deploys.
Do not edit files yet.
```

## Auth Task Prompt

```text
Connect Supabase Auth to this project. Users should be able to sign up
with email/password and sign in with Google OAuth. After authenticating,
they should land on a dashboard that shows their recent agent queries.

My Supabase project is already connected via MCP. Check the schema and
tell me what tables I need to add for user-specific query history.
```

## Billing Task Prompt

```text
Set up Stripe billing with two tiers:
Free tier: 10 agent queries per month, no credit card required
Pro tier: $9/month, 500 agent queries per month

When a free-tier user hits their limit, show them an upgrade prompt.
Use Stripe Checkout for the payment flow.
Store the subscription status in Supabase on the user_profiles table.

I have the Stripe MCP connected. Check what products already exist
in my account before creating new ones.
```

## Production Smoke Test

- Homepage loads without a crash.
- Email/password signup works.
- Google OAuth works if configured.
- Logged-out users cannot access the dashboard.
- Logged-in users land on the dashboard.
- One agent query completes end-to-end.
- Query history appears after refresh.
- Stripe test checkout completes.
- Subscription state updates after webhook delivery.
- Mobile-width layout is usable.

## Portfolio Output

By the end of Week 6, the README should include:

- `Design Decisions`: screenshots and rationale for the chosen UI direction.
- `Launch Notes`: what worked, what broke, and what changed after production testing.
- `Production Safety`: the hooks added in the Sunday safety session.
