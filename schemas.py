from pydantic import BaseModel
from typing import Optional, List

class LoginSchema(BaseModel):
  email: str
  password: str
  
  class Config:
    from_attributes = True

class UserSchema(BaseModel):
  name: str
  email: str
  password: str
  status: Optional[bool]
  admin: Optional[bool]
  
  class Config:
    from_attributes = True
    
class OrderSchema(BaseModel):
  user_id: int
  
  class Config:
    from_attributes = True
  
class OrderItemSchema(BaseModel):
  quantity: int
  flavor: str
  size: str
  unit_price: float
  
  class Config:
    from_attributes = True
  
class OrderResponseSchema(BaseModel):
  id: int
  status:str
  price: float
  items: List[OrderItemSchema]
  
  class Config:
    from_attributes = True