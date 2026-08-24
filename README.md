# Little Lemon Restaurant API (Capstone Project)

A Django REST Framework API for the Little Lemon restaurant, covering menu
management and table bookings, backed by MySQL, with token-based user
authentication via Djoser.

## Features
- Django serves a static HTML landing page (`/`)
- Menu API (list/retrieve public, create/update/delete requires auth)
- Table booking API (all actions require auth) - GET, POST, PUT, DELETE
- User registration & token authentication via Djoser
- MySQL database backend
- Unit tests for the menu and booking endpoints
- Django admin for managing data directly

## Setup

1. Clone the repo and create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Create a MySQL database and update `littlelemon/settings.py` with your
   `NAME`, `USER`, `PASSWORD`, `HOST`, and `PORT`.

4. Run migrations:
   ```
   python manage.py makemigrations restaurant
   python manage.py migrate
   ```

5. Create a superuser (for `/admin/` and to test auth):
   ```
   python manage.py createsuperuser
   ```

6. Run the dev server:
   ```
   python manage.py runserver
   ```

7. See `Readme.txt` for the full list of API paths to test (e.g. with
   Insomnia).

## Running tests
```
python manage.py test
```
