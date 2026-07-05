# File Description: SQLAlchemy model for complete student academic and personal records.
# Project Name: Student Management System

from datetime import datetime, timezone

from extensions import db


class Student(db.Model):
    """Represents one student profile managed by the administrator."""

    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(30), unique=True, nullable=False, index=True)
    full_name = db.Column(db.String(120), nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    phone_number = db.Column(db.String(20), nullable=False)
    department = db.Column(db.String(80), nullable=False, index=True)
    academic_year = db.Column(db.String(20), nullable=False, index=True)
    section = db.Column(db.String(10), nullable=False)
    cgpa = db.Column(db.Float, nullable=False)
    attendance_percentage = db.Column(db.Float, nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text, nullable=False)
    city = db.Column(db.String(80), nullable=False)
    state = db.Column(db.String(80), nullable=False)
    zip_code = db.Column(db.String(12), nullable=False)
    parent_name = db.Column(db.String(120), nullable=False)
    parent_contact = db.Column(db.String(20), nullable=False)
    admission_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="Active", index=True)
    profile_image = db.Column(db.String(255), nullable=True)
    created_at = db.Column(
        db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # -----------------------------------------
    # Function:
    # Initializes a student with validated form data.
    #
    # Parameters:
    # **kwargs: Student field values.
    #
    # Returns:
    # None
    # -----------------------------------------
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def __repr__(self):
        return f"<Student {self.student_id} - {self.full_name}>"
