import os, hmac, hashlib, base64, time
from jose import jwt
from passlib.context import CryptContext

pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")

JWT_SECRET = os.getenv("JWT_SECRET", "replace_with_secret")
JWT_ALG = os.getenv("JWT_ALGORITHM", "HS256")

def hash_password(password: str) -> str:
    return pwd_ctx.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_ctx.verify(password, hashed)

def create_jwt(subject: str) -> str:
    payload = {"sub": subject, "iat": int(time.time())}
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALG)
    return token

def verify_jwt(token: str):
    return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALG])

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "replace_webhook_secret")

def sign_webhook(body: bytes) -> str:
    digest = hmac.new(WEBHOOK_SECRET.encode(), body, hashlib.sha256).digest()
    return base64.b64encode(digest).decode()

def verify_webhook_signature(body: bytes, signature: str) -> bool:
    expected = sign_webhook(body)
    # use compare_digest to avoid timing attacks
    return hmac.compare_digest(expected, signature)