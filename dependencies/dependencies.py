from fastapi import Depends, HTTPException
from app.main import SECRET_KEY, ALGORITHM, oauth2_schema
from models.models import db, User
from sqlalchemy.orm import sessionmaker, Session
from jose import jwt, JWTError

def session():
  try:
    Session = sessionmaker(bind=db)
    session = Session()  
    yield session
  finally:
    session.close()
    
    
def verify_token(token: str = Depends(oauth2_schema), session: Session = Depends(session)):
  try: 
    dic_info = jwt.decode(token, SECRET_KEY, ALGORITHM)
    user_id = int(dic_info.get("sub"))
  except JWTError:
    raise HTTPException(status_code=401, detail="Access denied")

  user = session.query(User).filter(User.id==user_id).first()
  if not user:
    raise HTTPException(status_code=401, detail="Invalid access")
  return user
    