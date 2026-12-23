# Student Management System

A web-based Student Management System developed using Python and Django. This project provides a simple platform for managing student information, including registration, viewing, updating, deleting, and filtering student records.
It mainly focuses on backend development skills.

## Features

- **Student Management:** Add, view, update, and delete student records.
- **Student Information:** Manage student names, age, department, and grade.
- **Department Filtering:** Filter student records by department.
- **User Authentication:** User registration and login functionality.
- **Admin Panel:** Manage application data through Django's built-in administration interface.
- **Database Management:** Store and manage student records using SQLite.

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, Inline CSS and JS (beginner level)
- **Database:** SQLite
- **Version Control:** Git and GitHub
- **Development Environment:** VS Code

## Project Structure

```text
student_project/
│
├── school_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── students/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── .gitignore
└── manage.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/solo-moon12/student-management-systems.git
```

### 2. Navigate to the project directory

```bash
cd student-management-systems
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Django

```bash
python -m pip install Django
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## Learning Objectives

This project helped me practice and improve my understanding of:

- Django project and application structure.
- Models and database relationships.
- Views, URL routing, and templates.
- CRUD operations.
- User authentication.
- GET requests and filtering data.
- Working with Git and GitHub.

## Author

**Solomon Mehabew**

GitHub: [@solo-moon12](https://github.com/solo-moon12)

---

*Developed as a practical project to strengthen my Python and Django web development skills.*
