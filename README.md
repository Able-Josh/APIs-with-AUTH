
# K.C 5.0 Endpoints Overview

This workspace contains several FastAPI-based RESTful APIs for different use cases. Each API stores data in local JSON files for simplicity.

## 1. Job Application Tracker API
- **Features:** Login to add an application, login view applications.
- **Endpoints:**  
	- `POST /applications` (add)  
	- `GET /applications` (list)  
- **Files:** `ApplicationAPI.py`, `file_handler.py`, `applications.json`
- **Security:**  
	- Implements OAuth2 authentication with JWT tokens.  
	- Endpoints require a valid token, obtained via `/login`.

## 2. Notes App API
- **Features:** Login to create, read notes.
- **Endpoints:**  
	- `POST /login`   
	- `POST /notes`  
	- `GET /notes`
- **Files:** `NotesAPI.py`, `notes.json`, individual note text files
- **Security:**  
	- Implements OAuth2 authentication with JWT tokens.  
	- Endpoints require a valid token, obtained via `/login`.

## 3. Secure Shopping Cart API
- **Features:** Public sees all products, Login as Admin to add product, Login as customer to add to cart.
- **Endpoints:**  
	- `POST /admin/add-product`  
	- `POST /cart/add`  
	- `GET products`
- **Files:** `auth.py`, `products.json`, `cart.json`, `users.json`
- **Security:**  
	- Implements OAuth2 authentication with JWT tokens in `auth.py`.  
	- Endpoints require a valid token, obtained via `/login`.

## 4. Secure Student Portal API
- **Features:** Register students by username, password and grades, login to view grades.
- **Endpoints:**  
	- `POST /register`  
	- `POST /login`  
	- `GET /grades`
- **Files:** `Result-manager.py`, `students.json`
- **Security:**  
	- Implements OAuth2 authentication with JWT tokens.  
	- Endpoints require a valid token, obtained via `/login`.

---

**Note:**  
- All APIs use OAuth2 authentication and JWT tokens.  
- Users must authenticate via the `/login` endpoint to access protected resources.
