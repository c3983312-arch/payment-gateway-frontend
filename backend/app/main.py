from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import Optional
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from passlib.context import CryptContext
import jwt
import datetime

# ---------------------------
# CONFIGURAÇÕES
# ---------------------------

SECRET_KEY = "SUA_CHAVE_SECRETA_AQUI"   # Trocar depois!!!
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

DATABASE_URL = "sqlite:///./database.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# ---------------------------
# TABELA DE USUÁRIOS
# ---------------------------

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    password = Column(String)


Base.metadata.create_all(bind=engine)

# ---------------------------
# MODELOS Pydantic
# ---------------------------

class UserRegister(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

# ---------------------------
# FASTAPI APP
# ---------------------------

app = FastAPI()

# ---------------------------
# CORS (OBRIGATÓRIO PRO FRONT FUNCIONAR)
# ---------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"]
)

# ---------------------------
# DEPENDÊNCIA DB
# ---------------------------

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------------------
# FUNÇÕES AUXILIARES
# ---------------------------

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str):
    return pwd_context.verify(password, hashed)

def create_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.datetime.utcnow() + datetime.timedelta(hours=12)
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

# ---------------------------
# ENDPOINT: REGISTRO
# ---------------------------

@app.post("/auth/register")
def register_user(user: UserRegister, db: Session = Depends(get_db)):
    # Verificar se já existe
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(400, "Email já cadastrado.")

    new_user = User(
        email=user.email,
        password=hash_password(user.password)
    )
    db.add(new_user)
    db.commit()

    return {"message": "Usuário cadastrado com sucesso!"}

# ---------------------------
# ENDPOINT: LOGIN
# ---------------------------

@app.post("/auth/login", response_model=TokenResponse)
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()

    if not db_user:
        raise HTTPException(401, "Email não encontrado.")

    if not verify_password(user.password, db_user.password):
        raise HTTPException(401, "Senha incorreta.")

    token = create_token({"sub": db_user.email})

    return TokenResponse(access_token=token)

# ---------------------------
# TESTE DE PROTEÇÃO (opcional)
# ---------------------------

@app.get("/auth/test")
def test_route():
    return {"message": "Backend funcionando!"}
