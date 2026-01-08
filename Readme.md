# Ease Your Task 📝

Ease Your Task is a Django-based task management application that allows users to
manage personal tasks securely.

## Features
- User registration & login
- Create, edit, delete tasks
- Mark tasks as completed (AJAX)
- Search & pagination
- Profile view & edit
- Bootstrap-based UI

## Tech Stack
- Django
- SQLite (Dev)
- Bootstrap 5
- JavaScript (AJAX)

## Setup Instructions

```bash
git clone https://github.com/Honey243/ease-your-task.git
cd ease-your-task
python -m venv .venv
.venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py runserver
