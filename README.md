# 🎓 Student Management System

A full-stack web application built with **Flask** and **MySQL** that allows administrators to manage student records with a clean dashboard, authentication system, and full CRUD functionality.

---

## ✨ Features

- 🔐 **User Authentication** — Register, login, and logout with hashed passwords
- 📊 **Dashboard** — Overview of total students, users, and courses with recent activity
- 👨‍🎓 **Student Management** — Add, view, edit, and delete student records
- 🔍 **Search** — Filter students by name or course in real time
- 🛡️ **Protected Routes** — All student data pages require login
- 🎨 **Custom UI** — Styled with vanilla CSS and a responsive navbar

---

## 🛠️ Tech Stack

| Layer      | Technology          |
|------------|---------------------|
| Backend    | Python, Flask        |
| Database   | MySQL (via PyMySQL)  |
| Templating | Jinja2               |
| Frontend   | HTML, CSS (Vanilla)  |
| Auth       | Werkzeug password hashing |
| Config     | python-dotenv        |

---

## 📁 Project Structure

```
Student-Management-System/
│
├── app.py                  # Main Flask application & all routes
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (NOT pushed to GitHub)
├── .gitignore              # Files excluded from version control
│
├── templates/              # Jinja2 HTML templates
│   ├── base.html           # Base layout with navbar & flash messages
│   ├── home.html           # Landing page
│   ├── dashboard.html      # Stats dashboard with recent students
│   ├── students.html       # Full student list with search & actions
│   ├── add_student.html    # Form to add a new student
│   ├── edit_student.html   # Form to edit an existing student
│   ├── login.html          # Login page
│   └── register.html       # Registration page
│
└── static/
    ├── css/
    │   └── styles.css      # Global stylesheet
    ├── js/                 # JavaScript files
    └── images/             # Static image assets
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- MySQL Server running locally

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Student-Management-System.git
cd Student-Management-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the database

Open MySQL and run the following:

```sql
CREATE DATABASE student_management;

USE student_management;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    course VARCHAR(100) NOT NULL,
    age INT NOT NULL
);
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
MYSQL_DATABASE_HOST=localhost
MYSQL_DATABASE_USER=root
MYSQL_DATABASE_PASSWORD=your_mysql_password
MYSQL_DATABASE_DB=student_management
SECRET_KEY=your-long-random-secret-key
```

### 6. Run the application

```bash
python app.py
```

Then open your browser and go to: **http://127.0.0.1:5000**

---

## 📸 Pages Overview

| Page        | URL                        | Auth Required |
|-------------|----------------------------|---------------|
| Home        | `/`                        | ❌            |
| Register    | `/register`                | ❌            |
| Login       | `/login`                   | ❌            |
| Dashboard   | `/dashboard`               | ✅            |
| Students    | `/students`                | ✅            |
| Add Student | `/add-student`             | ✅            |
| Edit Student| `/student/<id>/edit-student` | ✅          |
| Delete Student | `/student/<id>/delete`  | ✅            |
| Logout      | `/logout`                  | ✅            |

---

## 🔒 Security Notes

- Passwords are hashed using **Werkzeug's** `generate_password_hash`
- All sensitive credentials are stored in `.env` and excluded from version control
- All database queries use **parameterized statements** to prevent SQL injection
- Session-based authentication protects all admin routes

---

## 📦 Dependencies

See [`requirements.txt`](requirements.txt) for the full list. Key packages:

- `Flask` — Web framework
- `Flask-MySQL` — MySQL integration for Flask
- `PyMySQL` — Python MySQL driver
- `Werkzeug` — Password hashing utilities
- `python-dotenv` — Loads `.env` variables into the app

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
