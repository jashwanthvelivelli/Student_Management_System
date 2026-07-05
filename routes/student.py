# File Description: Student CRUD, filtering, image upload, CSV import, and CSV export routes.
# Project Name: Student Management System

import csv
import io
import re
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from flask import (
    Blueprint,
    Response,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)
from sqlalchemy import or_
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.utils import secure_filename

from extensions import db
from models.student import Student
from routes.auth import login_required


student_bp = Blueprint("student", __name__, url_prefix="/students")
ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
CSV_FIELDS = [
    "student_id",
    "full_name",
    "email",
    "phone_number",
    "department",
    "academic_year",
    "section",
    "cgpa",
    "attendance_percentage",
    "date_of_birth",
    "gender",
    "address",
    "city",
    "state",
    "zip_code",
    "parent_name",
    "parent_contact",
    "admission_date",
    "status",
]


# -----------------------------------------
# Function:
# Checks whether an uploaded image has an allowed file extension.
#
# Parameters:
# filename (str)
#
# Returns:
# bool: True when the extension is allowed.
# -----------------------------------------
def allowed_image(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_IMAGE_EXTENSIONS


# -----------------------------------------
# Function:
# Converts date input into a Python date object.
#
# Parameters:
# value (str), field_label (str), errors (list)
#
# Returns:
# date | None: Parsed date when valid.
# -----------------------------------------
def parse_date(value, field_label, errors):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        errors.append(f"{field_label} must be a valid date.")
        return None


# -----------------------------------------
# Function:
# Validates and normalizes form values for student create/update actions.
#
# Parameters:
# form (ImmutableMultiDict), student_id (int | None)
#
# Returns:
# tuple: Clean data dictionary and validation errors.
# -----------------------------------------
def validate_student_form(form, current_student_pk=None):
    errors = []
    data = {field: form.get(field, "").strip() for field in CSV_FIELDS}

    required_fields = [field for field in CSV_FIELDS if field != "status"]
    for field in required_fields:
        if not data[field]:
            errors.append(f"{field.replace('_', ' ').title()} is required.")

    if data["email"] and not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", data["email"]):
        errors.append("Email format is invalid.")

    if data["phone_number"] and not re.match(r"^\+?[0-9]{10,15}$", data["phone_number"]):
        errors.append("Phone number must contain 10 to 15 digits.")

    if data["parent_contact"] and not re.match(r"^\+?[0-9]{10,15}$", data["parent_contact"]):
        errors.append("Parent contact must contain 10 to 15 digits.")

    if data["student_id"] and not re.match(r"^[A-Za-z0-9-]{3,30}$", data["student_id"]):
        errors.append("Student ID must be 3-30 letters, numbers, or hyphens.")

    try:
        data["cgpa"] = float(data["cgpa"])
        if data["cgpa"] < 0 or data["cgpa"] > 10:
            errors.append("CGPA must be between 0 and 10.")
    except ValueError:
        errors.append("CGPA must be a number.")

    try:
        data["attendance_percentage"] = float(data["attendance_percentage"])
        if data["attendance_percentage"] < 0 or data["attendance_percentage"] > 100:
            errors.append("Attendance must be between 0 and 100.")
    except ValueError:
        errors.append("Attendance must be a number.")

    data["date_of_birth"] = parse_date(data["date_of_birth"], "Date of birth", errors)
    data["admission_date"] = parse_date(data["admission_date"], "Admission date", errors)
    data["status"] = data["status"] if data["status"] in {"Active", "Inactive"} else "Active"

    duplicate_student = Student.query.filter_by(student_id=data["student_id"]).first()
    if duplicate_student and duplicate_student.id != current_student_pk:
        errors.append("A student with this Student ID already exists.")

    duplicate_email = Student.query.filter_by(email=data["email"]).first()
    if duplicate_email and duplicate_email.id != current_student_pk:
        errors.append("A student with this email already exists.")

    return data, errors


# -----------------------------------------
# Function:
# Saves an uploaded profile photo and returns the stored relative path.
#
# Parameters:
# file_storage (FileStorage)
#
# Returns:
# str | None: Stored path for database use.
# -----------------------------------------
def save_profile_image(file_storage):
    if not file_storage or not file_storage.filename:
        return None
    if not allowed_image(file_storage.filename):
        raise ValueError("Profile image must be png, jpg, jpeg, gif, or webp.")

    filename = secure_filename(file_storage.filename)
    extension = filename.rsplit(".", 1)[1].lower()
    unique_name = f"{uuid4().hex}.{extension}"
    upload_dir = Path(current_app.root_path) / current_app.config["UPLOAD_FOLDER"]
    upload_dir.mkdir(parents=True, exist_ok=True)
    file_storage.save(upload_dir / unique_name)
    return f"images/uploads/{unique_name}"


@student_bp.route("/")
@login_required
def list_students():
    """Lists students with search, filter, sort, and pagination controls."""
    page = request.args.get("page", 1, type=int)
    search = request.args.get("search", "").strip()
    department = request.args.get("department", "").strip()
    status = request.args.get("status", "").strip()
    sort = request.args.get("sort", "created_at")
    direction = request.args.get("direction", "desc")

    query = Student.query
    if search:
        query = query.filter(
            or_(
                Student.student_id.ilike(f"%{search}%"),
                Student.full_name.ilike(f"%{search}%"),
                Student.email.ilike(f"%{search}%"),
                Student.department.ilike(f"%{search}%"),
            )
        )
    if department:
        query = query.filter_by(department=department)
    if status:
        query = query.filter_by(status=status)

    sort_column = getattr(Student, sort, Student.created_at)
    query = query.order_by(sort_column.asc() if direction == "asc" else sort_column.desc())
    pagination = query.paginate(page=page, per_page=8, error_out=False)
    departments = [row[0] for row in db.session.query(Student.department).distinct().all()]

    return render_template(
        "students.html",
        students=pagination.items,
        pagination=pagination,
        departments=departments,
        search=search,
        selected_department=department,
        selected_status=status,
        sort=sort,
        direction=direction,
    )


@student_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_student():
    """Creates a new student after validating all submitted fields."""
    if request.method == "POST":
        data, errors = validate_student_form(request.form)
        try:
            profile_image = save_profile_image(request.files.get("profile_image"))
        except ValueError as error:
            errors.append(str(error))

        if errors:
            for error in errors:
                flash(error, "danger")
            return render_template("add_student.html", form=request.form)

        student = Student(**data, profile_image=profile_image)
        try:
            db.session.add(student)
            db.session.commit()
            flash("Student added successfully.", "success")
            return redirect(url_for("student.list_students"))
        except SQLAlchemyError:
            db.session.rollback()
            flash("Unable to save student due to a database error.", "danger")

    return render_template("add_student.html", form={})


@student_bp.route("/<int:student_pk>")
@login_required
def student_details(student_pk):
    """Shows the complete profile for one student."""
    student = Student.query.get_or_404(student_pk)
    return render_template("student_details.html", student=student)


@student_bp.route("/<int:student_pk>/edit", methods=["GET", "POST"])
@login_required
def edit_student(student_pk):
    """Updates an existing student record after validation."""
    student = Student.query.get_or_404(student_pk)
    if request.method == "POST":
        data, errors = validate_student_form(request.form, student.id)
        try:
            profile_image = save_profile_image(request.files.get("profile_image"))
        except ValueError as error:
            errors.append(str(error))

        if errors:
            for error in errors:
                flash(error, "danger")
            return render_template("edit_student.html", student=student, form=request.form)

        for key, value in data.items():
            setattr(student, key, value)
        if profile_image:
            student.profile_image = profile_image

        try:
            db.session.commit()
            flash("Student updated successfully.", "success")
            return redirect(url_for("student.student_details", student_pk=student.id))
        except SQLAlchemyError:
            db.session.rollback()
            flash("Unable to update student due to a database error.", "danger")

    return render_template("edit_student.html", student=student, form=student)


@student_bp.route("/<int:student_pk>/delete", methods=["POST"])
@login_required
def delete_student(student_pk):
    """Deletes a student record after confirmation from the interface."""
    student = Student.query.get_or_404(student_pk)
    db.session.delete(student)
    db.session.commit()
    flash("Student deleted successfully.", "info")
    return redirect(url_for("student.list_students"))


@student_bp.route("/export")
@login_required
def export_students():
    """Exports all students to a CSV file for reporting."""
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(CSV_FIELDS)
    for student in Student.query.order_by(Student.full_name.asc()).all():
        writer.writerow([getattr(student, field) for field in CSV_FIELDS])
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=students.csv"},
    )


@student_bp.route("/import", methods=["POST"])
@login_required
def import_students():
    """Imports student rows from a CSV file using the same backend validation."""
    csv_file = request.files.get("csv_file")
    if not csv_file or not csv_file.filename.endswith(".csv"):
        flash("Please upload a valid CSV file.", "danger")
        return redirect(url_for("student.list_students"))

    stream = io.StringIO(csv_file.stream.read().decode("utf-8-sig"), newline=None)
    reader = csv.DictReader(stream)
    imported = 0
    for row in reader:
        data, errors = validate_student_form(row)
        if errors:
            continue
        db.session.add(Student(**data))
        imported += 1
    db.session.commit()
    flash(f"Imported {imported} student records.", "success")
    return redirect(url_for("student.list_students"))
