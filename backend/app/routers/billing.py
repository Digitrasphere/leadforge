from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
import stripe
from ..config import settings
from ..deps import get_db, get_current_user
from ..models import Subscription

router = APIRouter()

@router.post("/checkout")
def create_checkout_session(db: Session = Depends(get_db), user=Depends(get_current_user)):
    if not settings.STRIPE_API_KEY or not settings.STRIPE_PRICE_ID:
        raise HTTPException(status_code=400, detail="Stripe not configured")
    stripe.api_key = settings.STRIPE_API_KEY
    session = stripe.checkout.Session.create(
        mode="subscription",
        line_items=[{"price": settings.STRIPE_PRICE_ID, "quantity": 1}],
        success_url="https://example.com/success",
        cancel_url="https://example.com/cancel",
        client_reference_id=str(user.id),
    )
    return {"checkout_url": session.url}

@router.post("/webhook")
async def stripe_webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.body()
    sig = request.headers.get("stripe-signature")
    if not settings.STRIPE_WEBHOOK_SECRET:
        raise HTTPException(status_code=400, detail="Webhook secret not set")
    try:
        event = stripe.Webhook.construct_event(payload, sig, settings.STRIPE_WEBHOOK_SECRET)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    # Handle events (simplified)
    if event["type"] == "checkout.session.completed":
        data = event["data"]["object"]
        # Mark user subscription active (pseudo-logic; expand as needed)
        sub = Subscription(user_id=int(data.get("client_reference_id")), status="active")
        db.add(sub)
        db.commit()
    return {"received": True}
