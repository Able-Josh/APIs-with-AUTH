# Mini Shopping API with Cart

This project is a simple FastAPI-based shopping API for a supermarket, allowing users to view products, add items to a cart, and checkout. Data is stored in JSON files for easy management and demonstration.

## Features
- **View Products:** Retrieve a list of available supermarket products with their prices in Naira.
- **Add to Cart:** Add products to a shopping cart, specifying quantity. Cart items are updated if the product already exists.
- **Checkout:** View all items currently in the cart.

## Endpoints

### 1. Get Products
- **URL:** `/products`
- **Method:** GET
- **Description:** Returns a list of all available products.

### 2. Add Item to Cart
- **URL:** `/cart/add`
- **Method:** POST
- **Parameters:**
  - `product_id` (int): ID of the product to add
  - `qty` (int): Quantity to add
- **Description:** Adds a product to the cart or updates its quantity if already present.

### 3. Checkout Cart
- **URL:** `/cart/checkout`
- **Method:** GET
- **Description:** Returns all items in the cart. If the cart is empty, returns a message.

## Data Files
- `products.json`: Contains the list of products.
- `cart.json`: Stores the current cart items.


## Notes
- Prices are in Naira and use decimal notation.
- All data is stored locally in JSON files for simplicity.

---
Developed with FastAPI and Python
