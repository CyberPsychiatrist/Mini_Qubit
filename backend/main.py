from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3

app = FastAPI()

# ✅ Enable CORS so frontend JS can call the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # For dev. In production, replace "*" with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Pydantic models for request bodies
class UserSignup(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str


# ✅ DB helper
def get_db():
    conn = sqlite3.connect("elearning.db")
    conn.row_factory = sqlite3.Row
    return conn


# ----------------------
# Routes
# ----------------------

@app.post("/signup")
def signup(user: UserSignup):
    conn = get_db()
    try:
        conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", 
                     (user.username, user.password))
        conn.commit()
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Username already exists. Please log in instead.")
    finally:
        conn.close()
    return {"message": "Signup successful"}


@app.post("/login")
def login(user: UserLogin):
    conn = get_db()
    cursor = conn.execute("SELECT * FROM users WHERE username=? AND password=?", 
                          (user.username, user.password))
    row = cursor.fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Login successful", "username": user.username}


@app.get("/courses")
def get_courses():
    conn = get_db()
    cursor = conn.execute("SELECT * FROM courses")
    courses = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return {"courses": courses}


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    conn = get_db()
    cursor = conn.execute("SELECT * FROM courses WHERE id=?", (course_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Course not found")
    return dict(row)


@app.post("/courses/{course_id}/complete")
def complete_course(course_id: int, username: str):
    conn = get_db()
    cursor = conn.execute("SELECT id FROM users WHERE username=?", (username,))
    user = cursor.fetchone()
    if not user:
        conn.close()
        raise HTTPException(status_code=404, detail="User not found")

    conn.execute(
        "INSERT OR IGNORE INTO completed_courses (user_id, course_id) VALUES (?, ?)",
        (user["id"], course_id)
    )
    conn.commit()
    conn.close()
    return {"message": f"Course {course_id} marked as completed for {username}"}
