# Galerie Photo - Django Project

## Description
Galerie Photo is a Django web application that allows users to upload, organize, and share photos through albums.

## Features
- User registration and login
- User profiles with avatar and bio
- Upload photos
- Edit and delete own photos
- Create albums
- Edit and delete own albums
- Public, private, and shared albums
- Tags and tag filtering
- Comments system
- Search photos
- Pagination
- Responsive Bootstrap design

## Technologies
- Python
- Django
- MySQL
- Bootstrap
- HTML / CSS

## Installation

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver