🚀 Blogify Backend

A simple Flask REST API for Blogify with authentication and post management.

⚡ Features

User Register & Login (JWT Auth)

CRUD operations for blog posts

SQLite database with SQLAlchemy

Secure password hashing

🛠️ Tech

Flask, Flask-JWT-Extended, Flask-SQLAlchemy, Flask-Bcrypt, Flask-CORS

▶️ Run Locally
git clone https://github.com/your-username/blogify-backend.git
cd blogify-backend
python -m venv venv
source venv/bin/activate   # (Windows: venv\Scripts\activate)
pip install -r requirements.txt
flask run


API runs at 👉 http://127.0.0.1:5000

📡 Endpoints

POST /api/register – Register

POST /api/login – Login

GET /api/posts – Get posts

POST /api/posts – Create post (auth)

PUT /api/posts/<id> – Update post (auth)

DELETE /api/posts/<id> – Delete post (auth)
