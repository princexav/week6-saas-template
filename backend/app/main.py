from fastapi import Depends, FastAPI, Header, Request
from fastapi.middleware.cors import CORSMiddleware

from backend.app.agent.run_agent import run_capstone_agent
from backend.app.auth.supabase_client import get_current_user, get_supabase_admin
from backend.app.billing.stripe_client import (
    construct_webhook_event,
    create_checkout_session,
)
from backend.app.config import Settings, get_settings
from backend.app.models import AgentQueryRequest, AgentQueryResponse, CheckoutResponse

app = FastAPI(title="Week 6 SaaS Template API")

settings = get_settings()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.app_url, "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health() -> dict:
    return {"ok": True, "service": "week6-saas-template"}


@app.get("/api/auth/callback")
async def auth_callback() -> dict:
    return {
        "ok": True,
        "message": "Supabase client-side auth callback reached the API.",
    }


@app.post("/api/agent/query", response_model=AgentQueryResponse)
async def query_agent(
    body: AgentQueryRequest,
    user: dict = Depends(get_current_user),
    settings: Settings = Depends(get_settings),
    supabase=Depends(get_supabase_admin),
) -> AgentQueryResponse:
    result = await run_capstone_agent(
        prompt=body.prompt,
        user_id=user["id"],
        model=settings.agent_model,
    )

    # Students extend this insert as their agent response shape evolves.
    supabase.table("user_queries").insert(
        {
            "user_id": user["id"],
            "prompt": body.prompt,
            "answer": result.answer,
            "model": result.model,
        }
    ).execute()

    return AgentQueryResponse(
        answer=result.answer,
        sources=result.sources,
        model=result.model,
    )


@app.post("/api/billing/create-checkout-session", response_model=CheckoutResponse)
async def checkout(
    user: dict = Depends(get_current_user),
    settings: Settings = Depends(get_settings),
) -> CheckoutResponse:
    url = create_checkout_session(
        settings=settings,
        user_id=user["id"],
        email=user.get("email"),
    )

    return CheckoutResponse(url=url)


@app.post("/api/billing/webhook")
async def stripe_webhook(
    request: Request,
    stripe_signature: str | None = Header(default=None, alias="stripe-signature"),
    settings: Settings = Depends(get_settings),
    supabase=Depends(get_supabase_admin),
) -> dict:
    payload = await request.body()
    event = construct_webhook_event(settings, payload, stripe_signature)

    if event["type"] in {"checkout.session.completed", "customer.subscription.updated"}:
        data = event["data"]["object"]
        user_id = data.get("client_reference_id") or data.get("metadata", {}).get("user_id")
        if user_id:
            supabase.table("user_profiles").upsert(
                {
                    "id": user_id,
                    "subscription_tier": "pro",
                    "stripe_customer_id": data.get("customer"),
                    "stripe_subscription_id": data.get("subscription"),
                }
            ).execute()

    return {"received": True}
