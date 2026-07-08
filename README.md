# Student Management System

File Description: Professional project documentation for setup, usage, and portfolio presentation.  
Author Placeholder: JASHWANTH V
Project Name: Student Management System

## Project Overview

Student Management System is a complete Flask and MySQL web application for securely managing student records. It includes administrator authentication, dashboard analytics, CRUD operations, search, filters,  CSV import/export, profile image uploads, and responsive HTML/CSS/JavaScript screens.

## Features

- Secure admin login and logout with Werkzeug password hashing
- Session-based route protection and flash messages
- Dashboard statistics for students, CGPA, departments, attendance, year, and department distribution
- Add, edit, delete, search, filter, sort, and view student records
- Student photo upload with image validation
- CSV export and CSV import
- Frontend and backend validation
- Responsive sidebar, navbar, cards, forms, tables, and dark mode
- 404, 500, and database error handling

## Technology Stack

- Python 3.12+
- Flask
- Flask-SQLAlchemy
- MySQL
- PyMySQL
- Jinja2
- HTML5, CSS3, JavaScript

## Project Structure

```text
student-management-system/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
├── database.sql
├── models/
├── routes/
├── static/
└── templates/
```

## Installation

Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## MySQL Setup

Create the database and tables by importing `database.sql`:

```bash
mysql -u root -p < database.sql
```

Update `.env` with your local MySQL credentials:

```env
SECRET_KEY=replace-with-a-long-random-secret-key
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_DB=student_management_system
UPLOAD_FOLDER=static/images/uploads
```

## Running the Project

```bash
python main.py
```

Open `http://127.0.0.1:5000` in your browser.

Default admin credentials:

```text
Username: admin
Password: Admin@123
```

## Screenshots Section

Add screenshots of the login page, dashboard, student list, add student form, and student detail page after running the project.

## Future Improvements

- Add Flask-WTF CSRF tokens
- Add role-based permissions for multiple admin levels
- Add student attendance history records
- Add automated test coverage
- Add downloadable PDF student reports

## License

This project is provided for academic and portfolio use.

## Author

Author Placeholder: JASHWANTH V
