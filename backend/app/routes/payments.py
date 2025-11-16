from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
import uuid, json
from ..utils.db import SessionLocal, Payment, Customer
from ..services.inter_client import InterClient

router = APIRouter()
inter = InterClient()

class PixCreate(BaseModel):
    amount: float
    customer_email: str
    title: str = None
    description: str = None

@router.post("/pix")
async def create_pix(payload: PixCreate):
    db = SessionLocal()
    # find or create customer
    cust = db.query(Customer).filter(Customer.email == payload.customer_email).first()
    if not cust:
        cust = Customer(email=payload.customer_email)
        db.add(cust)
        db.commit()
        db.refresh(cust)

    txid = str(uuid.uuid4())
    amount_cents = int(round(payload.amount * 100))
    meta = {"title": payload.title, "description": payload.description}
    payment = Payment(
        external_id=txid,
        customer_id=cust.id,
        amount_cents=amount_cents,
        method="PIX",
        provider="INTER",
        status="pending",
        meta=json.dumps(meta)
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)

    # MOCK: se não tiver token do Inter retornamos um copia-e-cola falso
    try:
        resp = await inter.create_pix_cob(txid, payload.amount, payer_name=cust.email)
        # resp expected to contain qrcode or copia-e-cola; but we also attach title/description
    except Exception as e:
        # fallback mock response
        resp = {
            "txid": txid,
            "qrcode": "00020126580014br.gov.bcb.pix...FAKE_QR",
            "copiaecola": f"000201...TXID:{txid}|VALOR:{payload.amount:.2f}|TIT:{payload.title or ''}|DESC:{payload.description or ''}",
            "valor": f"{payload.amount:.2f}"
        }

    # Return combined object (frontend expects .pix and optionally title/description)
    return {
        "payment_id": payment.external_id,
        "status": payment.status,
        "pix": resp,
        "title": payload.title,
        "description": payload.description
    }
