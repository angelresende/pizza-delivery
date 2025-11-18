from fastapi import APIRouter, Depends, HTTPException
from app.main import brcrypt_context
from models.models import Order, User, OrderItem
from dependencies.dependencies import session, verify_token
from schemas import OrderSchema, OrderItemSchema, OrderResponseSchema
from sqlalchemy.orm import Session
from typing import List

order_router = APIRouter(prefix="/orders", tags=["orders"], dependencies=[Depends(verify_token)])

@order_router.get("/")
async def orders(session: Session = Depends(session), user: User = Depends(verify_token)):
  if not user.admin:
    raise HTTPException(status_code=401, detail="You do not have permission to access.")
  else:
    orders = session.query(Order).all()
    return {
      "orders": orders
    }
    
@order_router.get("/order/{order_id}")
async def only_one_order(order_id:int, session: Session = Depends(session), user: User = Depends(verify_token)):
  order = session.query(Order).filter(Order.id==order_id).first()
  if not order:
    raise HTTPException(status_code=400, detail="Order not found")
  if not user.admin and user.id != order.user_id:
    raise HTTPException(status_code=401, detail="You do not have permission to access.")
  return {
    "order_item_quantities": len(order.items),
    "order": order
  }

@order_router.get("/my-orders", response_model=List[OrderResponseSchema])
async def my_orders(session: Session = Depends(session), user: User = Depends(verify_token)):
  orders = session.query(Order).filter(Order.user_id==user.id).all()
  return orders

@order_router.post("/order")
async def order_create(schema_order: OrderSchema, session: Session = Depends(session)):
  new_order = Order(user_id=schema_order.user_id)
  session.add(new_order)
  session.commit()
  return {"message": f"Order create successfully. Order id: {new_order.id}"}


@order_router.post("/order/cancel/{order_id}")
async def order_cancel(order_id:int, session: Session = Depends(session), user: User = Depends(verify_token)):
  order = session.query(Order).filter(Order.id==order_id).first()
  if not order:
    raise HTTPException(status_code=400, detail="Order not found")
  if not user.admin and user.id != order.user_id:
    raise HTTPException(status_code=400, detail="You are not authorized to make this change.")
  order.status = "CANCELED"
  session.commit()
  return {
    "message": f"Order : {order_id} successfully canceled",
    "order": order
  }
  
@order_router.post("/order/include-item/{order_id}")
async def include_item(order_id:int,
                       ordem_item_schema:OrderItemSchema,
                       session: Session = Depends(session), 
                       user: User = Depends(verify_token)):
  order = session.query(Order).filter(Order.id==order_id).first()
  if not order:
    raise HTTPException(status_code=400, detail="Order not found")
  if not user.admin and user.id != order.user_id:
    raise HTTPException(status_code=400, detail="You are not authorized to make this change.")
  order_item = OrderItem( ordem_item_schema.quantity,
                          ordem_item_schema.flavor,
                          ordem_item_schema.size,
                          ordem_item_schema.unit_price,
                          order_id)
  order.calculate_price()
  session.add(order_item)
  session.commit()
  return {
    "message": "Order item successfully add",
    "item_id": order_item.id,
    "order_price": order.price
  }


@order_router.post("/order/remove-item/{order_item_id}")
async def include_item(order_item_id:int,
                       session: Session = Depends(session), 
                       user: User = Depends(verify_token)):
  order_item = session.query(OrderItem).filter(OrderItem.id==order_item_id).first()
  order = session.query(Order).filter(Order.id==order_item.order_id).first()
  if not order_item:
    raise HTTPException(status_code=400, detail="Order item not found")
  if not user.admin and user.id != order.user_id:
    raise HTTPException(status_code=400, detail="You are not authorized to make this change.")
  session.delete(order_item)
  order.calculate_price()
  session.add(order_item)
  session.commit()
  return {
    "message": "Order item successfully removed",
    "order_item_quantities": len(order.items),
    "order": order
  }

@order_router.post("/order/finish/{order_id}")
async def order_finish(order_id:int, session: Session = Depends(session), user: User = Depends(verify_token)):
  order = session.query(Order).filter(Order.id==order_id).first()
  if not order:
    raise HTTPException(status_code=400, detail="Order not found")
  if not user.admin and user.id != order.user_id:
    raise HTTPException(status_code=400, detail="You are not authorized to make this change.")
  order.status = "FINISHED"
  session.commit()
  return {
    "message": f"Order : {order_id} successfully finished",
    "order": order
  }