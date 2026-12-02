# Django Student Data Project

A Django CRUD application for managing student records with search support.

## Features

- Add, view, update and delete student records
- Search by roll number, name, department or section
- Django admin registration
- Responsive student table page
- SQLite database

## Project Structure

```text
.
|-- manage.py
|-- requirements.txt
|-- madhaiyanpro/
|   |-- settings.py
|   `-- urls.py
|-- myapp/
|   |-- admin.py
|   |-- models.py
|   |-- views.py
|   |-- urls.py
|   `-- migrations/
`-- frontend/
    |-- urls.py
    |-- templates/
    `-- static/
```

## Setup

Create and activate a virtual environment, then install dependencies:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Apply database migrations:

```powershell
python manage.py migrate
```

Start the development server:

```powershell
python manage.py runserver
```

Open: http://127.0.0.1:8000/front/table/

## Important URLs

| Page | URL |
|---|---|
| Student table | `/front/table/` |
| Add student | `/front/student/add/` |
| Update student | `/front/student/<id>/update/` |
| Delete student | `/front/student/<id>/delete/` |

## GitHub

Local virtual environments, SQLite database files and Python cache files are excluded by `.gitignore`.
