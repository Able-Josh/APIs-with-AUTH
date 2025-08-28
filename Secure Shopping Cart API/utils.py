import json

products_file = "products.json"
cart = "cart.json"
users = "users.json"

def save_products(products):
    try:
        with open(products_file, "w") as file:
            json.dump(products, file, indent=4)
    except:
        return {"message": "Error saving products"}

def load_products():
    try:
        with open(products_file, 'r') as file:
            products = json.load(file)
            return products
    except:
        return {"message": "Error loading products"}

def load_cart():
    try:
        with open(cart, 'r') as file:
            cart_data = json.load(file)
            return cart_data
    except:
        return {"message":"Error retrieving your cart"}
    
def save_cart(cart_items):
    try:
        with open(cart, "w") as file:
            json.dump(cart_items, file, indent=4)
    except:
        return {"message":"Error saving cart items"}

def load_users():
        with open(users, 'r') as file:
            user_data = json.load(file)
            return user_data
        
def save_users(user_data):
    with open(users, 'w') as file:
        json.dump(user_data, file, indent=4)