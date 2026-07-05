# File Description: SQLAlchemy model for administrator authentication records.
# Project Name: Student Management System

from datetime import datetime, timezone

from werkzeug.security import check_password_hash, generate_password_hash

from extensions import db


class Admin(db.Model):
    """Stores administrator login credentials and account metadata."""

    __tablename__ = "admins"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(
        db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    # -----------------------------------------
    # Function:
    # Initializes an administrator model instance.
    #
    # Parameters:
    # username (str), email (str), password (str)
    #
    # Returns:
    # None
    # -----------------------------------------
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.set_password(password)

    # -----------------------------------------
    # Function:
    # Hashes and stores an administrator password.
    #
    # Parameters:
    # password (str)
    #
    # Returns:
    # None
    # -----------------------------------------
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    # -----------------------------------------
    # Function:
    # Checks a plain password against the stored hash.
    #
    # Parameters:
    # password (str)
    #
    # Returns:
    # bool: True when the password matches.
    # -----------------------------------------
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<Admin {self.username}>"
