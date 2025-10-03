const API_URL = "http://127.0.0.1:8000";

// ✅ Handle Signup
document.getElementById("signup-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();

    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    const res = await fetch(`${API_URL}/signup`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ username, password })
    });

    const data = await res.json();
    if (res.ok) {
        alert(data.message);
        // Save username in localStorage and redirect to courses page
        localStorage.setItem("username", username);
        window.location.href = "index.html"; // go to courses page
    } else {
        alert(data.detail || "Signup failed");
    }
});

// ✅ Handle Login
document.getElementById("login-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();

    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    const res = await fetch(`${API_URL}/login`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ username, password })
    });

    const data = await res.json();
    if (res.ok) {
        alert(data.message);
        localStorage.setItem("username", data.username);
        window.location.href = "index.html"; // go to courses page
    } else {
        alert(data.detail || "Login failed");
    }
});

// ✅ Load Courses
async function loadCourses() {
    const res = await fetch(`${API_URL}/courses`);
    const data = await res.json();

    const courseList = document.getElementById("course-list");
    if (!courseList) return;

    courseList.innerHTML = "";
    data.courses.forEach(course => {
        const li = document.createElement("li");
        li.innerHTML = `
            <strong>${course.title}</strong> - ${course.description}
            <button onclick="viewCourse(${course.id})">View</button>
        `;
        courseList.appendChild(li);
    });
}

// ✅ View Course Details
async function viewCourse(courseId) {
    const res = await fetch(`${API_URL}/courses/${courseId}`);
    const course = await res.json();

    const details = document.getElementById("course-details");
    details.innerHTML = `
        <h3>${course.title}</h3>
        <p>${course.description}</p>
        <button onclick="completeCourse(${course.id})">Mark as Completed</button>
    `;
}

// ✅ Mark Course as Completed
async function completeCourse(courseId) {
    const username = localStorage.getItem("username");
    if (!username) {
        alert("Please log in first.");
        return;
    }

    const res = await fetch(`${API_URL}/courses/${courseId}/complete?username=${username}`, {
        method: "POST"
    });

    const data = await res.json();
    alert(data.message);
}

// ✅ Auto-load courses on index.html
if (document.getElementById("course-list")) {
    loadCourses();
}
