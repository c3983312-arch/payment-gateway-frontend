from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from ..utils.db import SessionLocal, User
from ..utils.security import hash_password, verify_password, create_jwt
from sqlalchemy.exc import IntegrityError

router = APIRouter()

class RegisterIn(BaseModel):
    email: EmailStr
    password: str

class LoginIn(BaseModel):
    email: EmailStr
    password: str

@router.post("/register")
def register_user(user: UserRegister):
    users = load_users()

    # verificar se email já existe
    for u in users:
        if u["email"] == user.email:
            return JSONResponse(
                status_code=400,
                content={"detail": "Email já cadastrado"}
            )

    # criar novo usuário
    new_user = {
        "email": user.email,
        "password": user.password  # depois faremos hash
    }

    users.append(new_user)
    save_users(users)

    return {"message": "Usuário registrado com sucesso!"}

@router.post("/login")
def login(payload: LoginIn):
    db = SessionLocal()
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_jwt(str(user.id))
    return {"access_token": token, "token_type": "bearer"}
    
    
