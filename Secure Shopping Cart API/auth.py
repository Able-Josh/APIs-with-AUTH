
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status, FastAPI
from pydantic import BaseModel, EmailStr
from typing import Annotated, Literal
import utils
import math
import jwt

app = FastAPI()
auth = OAuth2PasswordBearer(tokenUrl="login")
SECRET_KEY = "123456789ABCDEFGHI"
ALGORITHM = "HS256"

users = utils.load_users()
products = utils.load_products()
cart_items = utils.load_cart()

class Admin(BaseModel):
    name: str
    price: float

class Userorder(BaseModel):
    id: int
    quantity: int

class UserLogin(BaseModel):
    role: Annotated[Literal["customer","admin"],"Choose between customer and admin"]
    email: EmailStr
    password: str


@app.post("/login")
def login(details:UserLogin):
    role = details.role
    email = details.email
    password = details.password
    payload = {
        "user_email": email,
        "role": role
    }
    if role == "customer":
        for user in users:
            if user.get("role") == "customer" and user.get("email") == email and user.get("password") == password:
                token = jwt.encode(payload=payload, key=SECRET_KEY, algorithm=ALGORITHM)
                return {"token": token, "token_type": "bearer"}
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid customer login details")
    elif details.role == "admin":
        for user in users:
            if user.get("role") == "admin" and user.get("email") == email and user.get("password") == password:
                token = jwt.encode(payload=payload, key=SECRET_KEY, algorithm=ALGORITHM)
                return {"token": token, "token_type": "bearer"}
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid admin login details")

@app.post("/register", status_code=status.HTTP_201_CREATED)
def register(details:UserLogin):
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


@app.get("/products")
def get_products():
    return products


@app.post("/cart/add")
def add_item(order:Userorder, token=Depends(auth)):
    payload = jwt.decode(jwt=token, key=SECRET_KEY, algorithms=[ALGORITHM])
    role = payload.get("role")
    if role != "customer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Only customers can add to cart")
    email = payload.get("user_email")
    product_id = order.id
    qty = order.quantity
    for item in products:
        if item.get("id") == product_id:
            amount = math.ceil(qty * item.get("price",0))
            order_dict = {
                "id":product_id,
                "name":item.get("name"),
                "price":item.get("price",0),
                "quantity":qty,
                "amount":amount
            }
            for exist in cart_items:
                if exist["email"] == email:
                    if product_id == exist["orders"][0]["id"]:
                        exist["orders"][0]["quantity"] += qty
                        exist["orders"][0]["amount"] = exist["orders"][0]["quantity"] * exist["orders"][0]["price"]
                        utils.save_cart(cart_items)
                        return {
                            "product":item.get("name"),
                            "message":"Successfully added to cart"
                        }
                    exist["orders"].append(order_dict)
                    utils.save_cart(cart_items)
                    return {
                        "product":item.get("name"),
                        "message":"Successfully added to cart"
                    }
            cart_items.append({
                "email": email,
                "orders": [order_dict]
            })
            utils.save_cart(cart_items)
            return {
                "product":item.get("name"),
                "message":"Successfully added to cart"
            }
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product does not exist")

@app.post("/admin/add-product")
def add_product(product:Admin, token=Depends(auth)):
    payload = jwt.decode(jwt=token, key=SECRET_KEY, algorithms=[ALGORITHM])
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
    for prod in products:
        if prod.get("name") == name:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Product already exist.")
    products.append(items)
    utils.save_products(products)
    return {"message":f"{name} added successfully."}