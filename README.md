
---

# 🎓 Mini_Qubit

**Mini_Qubit** is a simple **e-learning prototype** built with **FastAPI (backend)**, **SQLite (database)**, and **HTML/CSS/JavaScript (frontend)**.

Learners can:

* View a list of available courses
* See course details when clicked
* Mark a course as completed
* Sign up and log in (basic auth)
* Track their own course progress

---

## 🚀 Features

* User signup & login (stored in SQLite)
* Course list and details page
* Mark course as completed per user
* Frontend state management with `localStorage`
* REST API with FastAPI
* SQLite database initialized with sample courses

---

## 📂 Project Structure

```
Mini_Qubit/
│── backend/
│   ├── main.py        # FastAPI backend logic
│   ├── database.py    # SQLite connection & init
│   ├── schema.sql     # Database schema & seed data
│   └── Qubit.db       # (auto-created after init)
│
│── frontend/
│   ├── index.html     # Course list page
│   ├── course.html    # Single course details
│   ├── login.html     # Login/signup page
│   ├── script.js      # Frontend JS logic
│   └── style.css      # Styling
│
│── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone this repository

```bash
git clone https://github.com/yourusername/Mini_Qubit.git
cd Mini_Qubit
```

### 2️⃣ Set up Python environment

Make sure you have **Python 3.9+** installed.

Create a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

Install dependencies:

```bash
pip install fastapi uvicorn
```

---

### 3️⃣ Initialize the Database

Run this command from the project root:

```bash
python -c "from backend.database import init_db; init_db()"
```

This will create an `Qubit.db` file and insert sample courses.

---

### 4️⃣ Start the Backend

Run FastAPI with Uvicorn:

```bash
uvicorn backend.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

You can test it in the browser at:

```
http://127.0.0.1:8000/docs
```

---

### 5️⃣ Run the Frontend

Option A: Open `frontend/index.html` directly in a browser.
Option B (recommended): Start a simple HTTP server from the `frontend/` folder:

```bash
cd frontend
python -m http.server 5500
```

Now visit:

```
http://127.0.0.1:5500/index.html
```

---

## 🔑 API Endpoints

### User

* `POST /signup?username=...&password=...` → create account
* `POST /login?username=...&password=...` → login

### Courses

* `GET /courses` → list all courses
* `GET /courses/{course_id}` → course details
* `POST /courses/{course_id}/complete?user_id=...` → mark completed

---

## 📸 Screenshots

### Home (Course List)

![Courses](https://via.placeholder.com/800x400?text=Mini_Qubit+-+Course+List)

### Course Details

![Course Details](https://via.placeholder.com/800x400?text=Mini_Qubit+-+Course+Details)

### Login

![Login](https://via.placeholder.com/800x400?text=Mini_Qubit+-+Login+Page)

---

## 🚧 Limitations

* Passwords are stored in plain text (not secure).
* No JWT tokens (uses localStorage for session).
* No role management (all users are learners).
* Prototype, not production-ready.

---

## 🔮 Future Improvements

* Hashing passwords with `bcrypt`
* Add JWT authentication
* Deploy on **Supabase (Postgres)** instead of SQLite
* Admin panel for adding new courses
* Progress dashboard for users

---

## 👨‍💻 Author

**Mini_Qubit** was built with ❤️ for learning purposes.

---