from fastapi import FastAPI
from pydantic import BaseModel
import cart
import math

app = FastAPI()

# class Product:
#     def __init__(self,id,name,price):
#         self.id = id
#         self.name = name
#         self.price = price
    
#     def details(self):
#         return self.id,self.name,self.price


products = cart.load_products()
cart_items = cart.load_cart()

@app.get("/products")
def get_products():
    return products



@app.post("/cart/add")
def add_item(product_id: int, qty: int):
    for item in products:
        if item.get("id") == product_id:
            amount = math.ceil(qty * item.get("price",0))
            item = {
                "id":product_id,
                "name":item.get("name"),
                "price":item.get("price",0),
                "quantity":qty,
                "amount":amount
                    }
            for exist in cart_items:
                if product_id == exist.get("id"):
                    exist["quantity"] = exist.get("quantity", 0) + qty
                    exist["amount"] = exist.get("quantity",0)*exist.get("price",0)
                    cart.save_cart(cart_items)
                    return item
            cart_items.append(item)
            cart.save_cart(cart_items)
            return item
        

@app.get("/cart/checkout")
def get_cart():
    if cart_items:
        return cart_items
    return {"message":"Cart is empty"}