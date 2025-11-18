from sqlalchemy import create_engine, Column, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy_utils.types import ChoiceType

db_url = "mysql+pymysql://app_user:app_password@db:3306/pizza_delivery"
db = create_engine(db_url)


Base = declarative_base()

class User(Base):
  __tablename__ = "users"
  id = Column("id", Integer, primary_key=True, autoincrement=True)
  name = Column("name", String(255)) 
  email = Column("email", String(255), nullable=False) 
  password = Column("password", String(255)) 
  status = Column("status", Boolean, default=True)
  admin = Column("admin", Boolean, default=False)
    
  def __init__(self, name, email, password,  status=True, admin=False):
    self.name = name
    self.email = email
    self.password = password
    self.status = status
    self.admin = admin

class Order(Base):
  __tablename__ = "orders"
  
  # STATUS_ORDERS = (
  #   ("PENDING", "PENDING"),
  #   ("CANCELED", "CANCELED"),
  #   ("FINISHED", "FINISHED")
  # )
  
  id = Column("id", Integer, primary_key=True, autoincrement=True)
  user_id = Column("user_id", ForeignKey("users.id"))
  status = Column("status", String(255)) 
  price = Column("price", Float) 
  items = relationship("OrderItem", cascade="all, delete")
  
  def __init__(self, user_id, status="PENDING", price=0):
    self.user_id = user_id
    self.status = status
    self.price = price
    
  def calculate_price(self):
    self.price = sum(item.unit_price * item.quantity for item in self.items)

class OrderItem(Base):
  __tablename__ = "order_items"
 
  id = Column("id", Integer, primary_key=True, autoincrement=True)
  order_id = Column("order_id", ForeignKey("orders.id"))
  quantity = Column("quantity", Integer)
  flavor = Column("flavor", String(255)) 
  size = Column("size", String(255)) 
  unit_price = Column("unit_price", Float) 
  
  
  def __init__(self, order_id, quantity, flavor,size, unit_price):
    self.order_id = order_id
    self.quantity = quantity
    self.flavor = flavor
    self.size = size
    self.unit_price = unit_price


