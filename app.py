from flask import Flask,render_template,request,url_for,flash,redirect,session
from flaskext.mysql import MySQL
from werkzeug.security import generate_password_hash,check_password_hash
from functools import wraps
import pymysql.cursors
import os
from dotenv import load_dotenv

load_dotenv()


app = Flask(__name__)


app.config['MYSQL_DATABASE_HOST'] = os.getenv('MYSQL_DATABASE_HOST', 'localhost')
app.config['MYSQL_DATABASE_USER'] = os.getenv('MYSQL_DATABASE_USER', 'root')
app.config['MYSQL_DATABASE_PASSWORD'] = os.getenv('MYSQL_DATABASE_PASSWORD')
app.config['MYSQL_DATABASE_DB'] = os.getenv('MYSQL_DATABASE_DB', 'student_management')
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

mysql = MySQL(app,cursorclass=pymysql.cursors.DictCursor)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):

        # If the user is not logged in, send them to login
        if "user_id" not in session:
            flash("Please login first.", "danger")
            return redirect(url_for("login"))

        # Otherwise run the original route function
        return f(*args, **kwargs)

    return decorated_function


@app.route('/')
def home():
     return render_template('home.html')



@app.route("/students")
@login_required
def students():

    conn = mysql.get_db()
    cur = conn.cursor()

    # Get search value from the URL
    search = request.args.get("search", "").strip()

    if search:

        cur.execute(
            """
            SELECT *
            FROM students
            WHERE name LIKE %s
               OR course LIKE %s
            ORDER BY name ASC
            """,
            (f"%{search}%", f"%{search}%")
        )

    else:

        cur.execute(
            """
            SELECT *
            FROM students
            ORDER BY name ASC
            """
        )

    students = cur.fetchall()

    cur.close()

    return render_template(
        "students.html",
        students=students
    )
@app.route("/dashboard")
@login_required
def dashboard():
    


    conn = mysql.get_db()
    cur = conn.cursor()

    # Total students
    cur.execute("SELECT COUNT(*) AS total_students FROM students")
    total_students = cur.fetchone()

    # Total users
    cur.execute("SELECT COUNT(*) AS total_users FROM users")
    total_users = cur.fetchone()

    # Total courses
    cur.execute("SELECT COUNT(DISTINCT course) AS total_courses FROM students")
    total_courses = cur.fetchone()

    # Recent students
    cur.execute("""
        SELECT *
        FROM students
        ORDER BY id DESC
        LIMIT 5
    """)
    recent_students = cur.fetchall()

    cur.close()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        total_users=total_users,
        total_courses=total_courses,
        recent_students=recent_students
    )


@app.route('/add-student', methods=['GET', 'POST'])
@login_required
def add_student():
    if request.method == "POST":

        name = request.form["name"]
        course = request.form["course"]
        age = request.form["age"]

        if name == "" or course == "" or age == "":
            flash("Please fill all the fields.", "danger")
            return render_template("add_student.html")

        if not age.isdigit() or int(age) < 16 or int(age) > 60:
            flash("Age must be between 16 and 60.", "danger")
            return render_template("add_student.html")

        conn = mysql.get_db()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO students (name, course, age) VALUES (%s, %s, %s)",
            (name, course, age)
        )

        conn.commit()
        cur.close()

        flash("Student added successfully!", "success")

        return redirect(url_for("students"))

    return render_template("add_student.html")

@app.route('/student/<int:id>/edit-student', methods=['GET', 'POST'])
@login_required
def edit_student(id):


    conn = mysql.get_db()
    cur = conn.cursor()


    if request.method == "POST":

      


        name = request.form["name"]
        course = request.form["course"]
        age = request.form["age"]

       
        if name == "" or course == "" or age == "":
            flash("All fields are required.", "danger")
            return redirect(f"/student/{id}/edit-student")

        
        cur.execute(
            """
            UPDATE students
            SET
                name = %s,
                course = %s,
                age = %s
            WHERE id = %s
            """,
            (name, course, age, id)
        )

       
        conn.commit()

       
        cur.close()

        flash("Student updated successfully!", "success")

        
        return redirect("/students")


    cur.execute(
        "SELECT * FROM students WHERE id = %s",
        (id,)
    )

    student = cur.fetchone()

    cur.close()

    return render_template(
        "edit_student.html",
        student=student
    )


@app.route('/student/<int:id>/delete', methods=['POST'])
@login_required
def delete_student(id):
 
    conn = mysql.get_db()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM students WHERE id = %s",
        (id,)
    )

    conn.commit()
    cur.close()

    flash("Student deleted successfully!", "success")

    return redirect("/students")
    




@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"].strip()
        email = request.form["email"].strip()
        password = request.form["password"]

        
        if username == "" or email == "" or password == "":
            flash("Please fill in all fields.", "danger")
            return redirect(url_for("register"))

        conn = mysql.get_db()
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )

        existing_user = cur.fetchone()

        if existing_user:
            flash("Email already exists.", "danger")
            cur.close()
            return redirect(url_for("register"))


        hashed_password = generate_password_hash(password)

        cur.execute(
            """
            INSERT INTO users (username, email, password)
            VALUES (%s, %s, %s)
            """,
            (username, email, hashed_password)
        )

        conn.commit()
        cur.close()

        flash("Registration successful! Please log in.", "success")

        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

   
    if "user_id" in session:
        return redirect(url_for("students"))

    if request.method == "POST":

        email = request.form["email"].strip()
        password = request.form["password"]

        conn = mysql.get_db()
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )

        user = cur.fetchone()

        if not user:
            flash("Invalid email or password.", "danger")
            cur.close()
            return redirect(url_for("login"))

        if not check_password_hash(user["password"], password):
            flash("Invalid email or password.", "danger")
            cur.close()
            return redirect(url_for("login"))

        session["user_id"] = user["id"]
        session["username"] = user["username"]

        cur.close()

        flash("Login successful!", "success")

        return redirect(url_for("students"))

    return render_template("login.html")





@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.", "success")

    return redirect(url_for("login"))






if __name__ == "__main__":
    app.run(debug=False)