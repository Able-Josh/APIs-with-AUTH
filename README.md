
# K.C 5.0 Endpoints Overview

This workspace contains several FastAPI-based RESTful APIs for different use cases. Each API stores data in local JSON files for simplicity.

## 1. Job Application Tracker API
- **Features:** Add, list, and search job applications.
- **Endpoints:**  
	- `POST /applications` (add)  
	- `GET /applications` (list)  
	- `GET /applications/search?status=pending` (search)
- **Files:** `ApplicationAPI.py`, `file_handler.py`, `applications.json`
- **Security:**  
	- Implements OAuth2 authentication with JWT tokens.  
	- Endpoints require a valid token, obtained via `/login`.

## 2. Notes App API
- **Features:** Create, read, update, and delete notes.
- **Endpoints:**  
	- `POST /notes`  
	- `GET /notes/{title}`  
	- `POST /notes/{title}`  
	- `DELETE /notes/{title}`
- **Files:** `NotesAPI.py`, `notes.json`, individual note text files
- **Security:**  
	- Implements OAuth2 authentication with JWT tokens.  
	- Endpoints require a valid token, obtained via `/login`.

## 3. Secure Shopping Cart API
- **Features:** View products, add to cart, checkout.
- **Endpoints:**  
	- `GET /products`  
	- `POST /cart/add`  
	- `GET /cart/checkout`
- **Files:** `auth.py`, `products.json`, `cart.json`, `users.json`
- **Security:**  
	- Implements OAuth2 authentication with JWT tokens in `auth.py`.  
	- Endpoints require a valid token, obtained via `/login`.

## 4. Secure Student Portal API
- **Features:** Add students, get all students, get student by name.
- **Endpoints:**  
	- `GET /students`  
	- `GET /students/{name}`  
	- `POST /students`
- **Files:** `Result-manager.py`, `students.json`
- **Security:**  
	- Implements OAuth2 authentication with JWT tokens.  
	- Endpoints require a valid token, obtained via `/login`.

---

**Note:**  
- All APIs use OAuth2 authentication and JWT tokens.  
- Users must authenticate via the `/login` endpoint to access protected resources.
