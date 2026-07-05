# File Description: Flask application factory, extension setup, routes, and error handlers.
# Project Name: Student Management System

from pathlib import Path

from flask import Flask, render_template, session
from sqlalchemy.exc import SQLAlchemyError

from config import Config
from extensions import db


# -----------------------------------------
# Function:
# Creates and configures the Flask application.
#
# Parameters:
# config_class (class): Configuration class for Flask.
#
# Returns:
# Flask: Fully configured Flask application.
# -----------------------------------------
def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    upload_path = Path(app.root_path) / app.config["UPLOAD_FOLDER"]
    upload_path.mkdir(parents=True, exist_ok=True)

    db.init_app(app)

    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.student import student_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(student_bp)

    @app.context_processor
    def inject_user_state():
        """Returns template variables used by the shared layout."""
        return {"current_admin": session.get("admin_username")}

    @app.errorhandler(404)
    def not_found(error):
        """Renders a friendly page when a requested route does not exist."""
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def internal_error(error):
        """Rolls back failed database work and renders the server error page."""
        db.session.rollback()
        return render_template("500.html"), 500

    @app.errorhandler(SQLAlchemyError)
    def database_error(error):
        """Handles database failures without exposing internal details."""
        db.session.rollback()
        return render_template("500.html", database_error=True), 500

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
