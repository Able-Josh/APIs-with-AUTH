from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel
import utils
import math
import auth
import jwt

app = FastAPI()


products = utils.load_products()
cart_items = utils.load_cart()


class Userorder(BaseModel):
    id: int
    quantity:int
    

@app.get("/products")
def get_products():
    return products



@app.post("/cart/add")
def add_item(order:Userorder,token=Depends(auth.auth)):
    payload = jwt.decode(jwt=token, key=auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
    role = payload.get("role")
    if role != "customer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Only customers can add to cart")
    email = payload.get("user_email")
    product_id = order.id
    qty = order.quantity
    for item in products:
        if item.get("id") == product_id:
            amount = math.ceil(qty * item.get("price",0))
            order = {
                "id":product_id,
                "name":item.get("name"),
                "price":item.get("price",0),
                "quantity":qty,
                "amount":amount
                    }
            for exist in cart_items:
                if exist["email"] == email:
                    if product_id == exist["orders"]["id"]:
                        exist["orders"]["quantity"] = exist["orders"]["quantity"] + qty
                        exist["orders"]["amount"] = exist["orders"]["quantity"]*exist["orders"]["price"]
                        utils.save_cart(cart_items)
                    exist["orders"].append(order)
                    utils.save_cart(cart_items)    
                cart_items.append({
                        "email": email,
                        "orders": [order]
                    })
                utils.save_cart(cart_items)
                return {
                    "product":item.get("name"),
                    "message":"Successfully added to cart"
                }
        
class Admin(BaseModel):
    name: str
    price: float

@app.post("/admin/add-product")
def add_product(product:Admin, token=Depends(auth.auth)):
    payload = jwt.decode(jwt=token, key=auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
    role = payload.get("role")
    if role != "admin":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Only admins can add a product")
    name = product.name
    price = product.price
    id = products[-1]["id"] + 1
    items = {
        "id":id,
        "name":name,
        "price":price
    }
    for product in products:
        if product.get("name") == name:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Product already exist.")
        products.append(items)
        return {"message":f"{name} added successfully."}
    
users = auth.users
@app.post("/register", status_code=status.HTTP_201_CREATED)
def register(details:auth.UserLogin):
    role = details.role
    email = details.email
    password = details.password

    for user in users:
        if user.get("email") == email:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")
    
    new_user = {
        "role": role,
        "email": email,
        "password": password
    }
    users.append(new_user)
    utils.save_users(users)
    return {"message": "User registered successfully"}