import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")

db_url = os.environ.get("DATABASE_URL")
if db_url and db_url.startswith("postgres://"):
    db_url = db_url.replace("postgres://", "postgresql://", 1)

app.config["SQLALCHEMY_DATABASE_URI"] = db_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# --- DATABASE MODELS ---
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    grade_class = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    assignments = db.relationship("Assignment", backref="student", lazy=True, cascade="all, delete-orphan")

class Assignment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    due_date = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(20), default="לביצוע")
    score = db.Column(db.Integer, nullable=True)
    student_id = db.Column(db.Integer, db.ForeignKey("student.id"), nullable=False)

with app.app_context():
    db.create_all()

# --- PRE-CONFIGURED TEACHERS LIST ---
TEACHERS = [
    {"name": "ישראל ישראלי", "tz": "123456789"}
]

# --- AUTHENTICATION ROUTES ---
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        tz = request.form.get("tz", "").strip()
        teacher = next((t for t in TEACHERS if t["name"] == name and t["tz"] == tz), None)
        if teacher:
            session["logged_in"] = True
            session["teacher_name"] = teacher["name"]
            return redirect(url_for("students_list"))
        flash("שם או מספר תעודת זהות שגויים")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# --- STUDENT MANAGEMENT ROUTES ---
@app.route("/students")
def students_list():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    students = Student.query.order_by(Student.id).all()
    return render_template("students.html", students=students)

@app.route("/students/add", methods=["POST"])
def add_student():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    name = request.form.get("name", "").strip()
    grade_class = request.form.get("grade_class", "").strip()
    phone = request.form.get("phone", "").strip()
    if name and grade_class and phone:
        new_student = Student(name=name, grade_class=grade_class, phone=phone)
        db.session.add(new_student)
        db.session.commit()
    return redirect(url_for("students_list"))

@app.route("/students/<int:student_id>")
def student_detail(student_id):
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    student = Student.query.get_or_404(student_id)
    return render_template("student_detail.html", student=student)

@app.route("/students/<int:student_id>/edit", methods=["POST"])
def edit_student(student_id):
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    student = Student.query.get_or_404(student_id)
    student.name = request.form.get("name", "").strip()
    student.grade_class = request.form.get("grade_class", "").strip()
    student.phone = request.form.get("phone", "").strip()
    db.session.commit()
    return redirect(url_for("student_detail", student_id=student.id))

# --- ASSIGNMENT & GRADE MANAGEMENT ROUTES ---
@app.route("/students/<int:student_id>/assignments/add", methods=["POST"])
def add_assignment(student_id):
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    title = request.form.get("title", "").strip()
    due_date = request.form.get("due_date", "").strip()

    if title and due_date:
        assignment = Assignment(
            title=title,
            due_date=due_date,
            status="לביצוע",
            score=None,
            student_id=student_id
        )
        db.session.add(assignment)
        db.session.commit()
    return redirect(url_for("student_detail", student_id=student_id))


@app.route("/assignments/<int:assignment_id>/edit", methods=["POST"])
def edit_assignment(assignment_id):
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    assignment = Assignment.query.get_or_404(assignment_id)
    assignment.title = request.form.get("title", "").strip()
    assignment.due_date = request.form.get("due_date", "").strip()
    
    raw_score = request.form.get("score", "").strip()
    assignment.score = int(raw_score) if raw_score.isdigit() else None

    # Automatically mark as submitted ("הוגשה") if a grade was entered
    if assignment.score is not None:
        assignment.status = "הוגשה"
    else:
        assignment.status = request.form.get("status", "לביצוע")

    db.session.commit()
    return redirect(url_for("student_detail", student_id=assignment.student_id))


if __name__ == "__main__":
    app.run(debug=True)
