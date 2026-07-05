# File Description: Dashboard routes and aggregate statistics for the admin home page.
# Project Name: Student Management System

from sqlalchemy import func

from flask import Blueprint, render_template

from extensions import db
from models.student import Student
from routes.auth import login_required


dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")


# -----------------------------------------
# Function:
# Builds counts grouped by one student field.
#
# Parameters:
# column: SQLAlchemy model column.
#
# Returns:
# list: Label and count dictionaries.
# -----------------------------------------
def grouped_counts(column):
    rows = (
        db.session.query(column, func.count(Student.id))
        .group_by(column)
        .order_by(func.count(Student.id).desc())
        .all()
    )
    return [{"label": row[0], "count": row[1]} for row in rows]


@dashboard_bp.route("/")
@login_required
def dashboard():
    """Displays student statistics and recent activity."""
    total_students = Student.query.count()
    average_cgpa = db.session.query(func.avg(Student.cgpa)).scalar() or 0
    total_departments = db.session.query(Student.department).distinct().count()
    average_attendance = (
        db.session.query(func.avg(Student.attendance_percentage)).scalar() or 0
    )
    recent_students = Student.query.order_by(Student.created_at.desc()).limit(5).all()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        average_cgpa=round(average_cgpa, 2),
        total_departments=total_departments,
        average_attendance=round(average_attendance, 2),
        students_by_department=grouped_counts(Student.department),
        students_by_year=grouped_counts(Student.academic_year),
        recent_students=recent_students,
    )
