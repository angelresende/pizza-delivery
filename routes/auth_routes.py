from fastapi import APIRouter, Depends, HTTPException
from app.main import brcrypt_context, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES, SECRET_KEY
from models.models import User
from dependencies.dependencies import session, verify_token
from schemas import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone

auth_router = APIRouter(prefix="/auth", tags=["auth"])

def create_token(user_id, token_duration=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)):
  expiration_date = datetime.now(timezone.utc) + token_duration
  dic_info = {"sub": str(user_id), "exp": expiration_date}
  encoded_jwt = jwt.encode(dic_info, SECRET_KEY, ALGORITHM)
  return encoded_jwt

def authenticate_user(email, password, session):
  user = session.query(User).filter(User.email==email).first()
  if not user:
    return False
  elif not brcrypt_context.verify(password, user.password):
    return False
  return user

@auth_router.get("/")
async def home():
  return {"message":"Access to authentication route", "authenticated": False}

@auth_router.post("/register")
async def register(schema_user: UserSchema, session: Session = Depends(session)):
  user = session.query(User).filter(User.email==schema_user.email).first()
  if user:
    raise HTTPException(status_code=400, detail="User already registered")
  else:
    encrypted_password = brcrypt_context.hash(schema_user.password)
    new_user = User(
      name=schema_user.name,
      email=schema_user.email,
      password=encrypted_password,
      status=schema_user.status,
      admin=schema_user.admin
    )
    session.add(new_user)
    session.commit()
    return {"message": f"user {schema_user.email} succesfully registered" }
  
@auth_router.post("/login")
async def login(schema_login: LoginSchema, session: Session = Depends(session)):
  user = authenticate_user(schema_login.email, schema_login.password, session)
  if not user:
    raise HTTPException(status_code=400, detail="User not found or Invalid credentials")
  else:
    access_token = create_token(user.id)
    refresh_token = create_token(user.id, token_duration=timedelta(days=7))
    return {
      "access_token": access_token,
      "refresh_token": refresh_token,
      "token_type" : "Bearer"
    }
    
@auth_router.get("/refresh")
async def use_refresh_token(user:User = Depends(verify_token)):
  access_token = create_token(user.id)
  return {
      "access_token": access_token,
      "token_type" : "Bearer"
    }
  
  