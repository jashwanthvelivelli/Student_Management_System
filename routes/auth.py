# File Description: Authentication routes for admin login, logout, and session handling.
# Project Name: Student Management System

from functools import wraps

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from models.admin import Admin


auth_bp = Blueprint("auth", __name__)


# -----------------------------------------
# Function:
# Protects routes from unauthorized access.
#
# Parameters:
# view_func (function): Flask view function.
#
# Returns:
# function: Wrapped function with login protection.
# -----------------------------------------
def login_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if "admin_id" not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("auth.login"))
        return view_func(*args, **kwargs)

    return wrapper


@auth_bp.route("/", methods=["GET", "POST"])
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Authenticates an administrator and starts a secure session."""
    if "admin_id" in session:
        return redirect(url_for("dashboard.dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Username and password are required.", "danger")
            return render_template("login.html")

        admin = Admin.query.filter_by(username=username).first()
        if admin and admin.check_password(password):
            session.clear()
            session.permanent = True
            session["admin_id"] = admin.id
            session["admin_username"] = admin.username
            flash("Login successful.", "success")
            return redirect(url_for("dashboard.dashboard"))

        flash("Invalid username or password.", "danger")

    return render_template("login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    """Clears the administrator session and redirects to login."""
    session.clear()
    flash("You have been logged out securely.", "info")
    return redirect(url_for("auth.login"))
