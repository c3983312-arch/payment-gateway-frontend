from fastapi import APIRouter, Request, Header, HTTPException
from ..utils.security import verify_webhook_signature
from ..utils.db import SessionLocal, Payment
import json

router = APIRouter()

@router.post("/inter")
async def inter_webhook(request: Request, x_signature: str = Header(None)):
    body = await request.body()
    if not x_signature or not verify_webhook_signature(body, x_signature):
        raise HTTPException(status_code=400, detail="Invalid signature")
    payload = await request.json()
    # simple example: expect payload with txid and status
    txid = payload.get("txid") or payload.get("id")
    status = payload.get("status") or payload.get("e2eStatus") or "unknown"
    db = SessionLocal()
    payment = db.query(Payment).filter(Payment.external_id == txid).first()
    if payment:
        payment.status = "paid" if status.lower() in ("paid","pago","concluido","success") else status
        db.add(payment)
        db.commit()
    return {"ok": True}