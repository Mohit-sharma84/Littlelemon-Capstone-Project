LITTLE LEMON CAPSTONE - API PATHS FOR PEER REVIEW
===================================================

Base URL (when running locally): http://127.0.0.1:8000/

1. Static HTML page (proves Django serves static HTML content)
   GET  /

2. User registration (Djoser)
   POST /auth/users/
   Body (JSON): { "username": "testuser", "password": "SomeStrongPass123", "email": "test@example.com" }

3. Obtain auth token (login)
   POST /auth/token/login/
   Body (JSON): { "username": "testuser", "password": "SomeStrongPass123" }
   Response includes an "auth_token" - use it as a header on the requests below:
   Authorization: Token <auth_token>

4. Log out (destroy token)
   POST /auth/token/logout/

5. Menu items
   GET    /restaurant/menu/            (list all - no auth required)
   POST   /restaurant/menu/            (create - auth required)
   GET    /restaurant/menu/<id>/       (retrieve one - no auth required)
   PUT    /restaurant/menu/<id>/       (update - auth required)
   DELETE /restaurant/menu/<id>/       (delete - auth required)

6. Table bookings
   GET    /restaurant/tables/          (list all - auth required)
   POST   /restaurant/tables/          (create - auth required)
   GET    /restaurant/tables/<id>/     (retrieve one - auth required)
   PUT    /restaurant/tables/<id>/     (update - auth required)
   DELETE /restaurant/tables/<id>/     (cancel booking - auth required)

7. Django admin (view/manage MySQL-backed data)
   GET /admin/

TESTING WITH INSOMNIA
----------------------
1. Import or manually create requests for the paths above.
2. Run the registration and login requests first to get an auth_token.
3. Add "Authorization: Token <auth_token>" as a header on any request marked
   "auth required" above.
4. Test GET, POST, PUT, and DELETE against the menu and booking endpoints.

NOTE: Remember to run `python manage.py migrate` and create a superuser
(`python manage.py createsuperuser`) before testing.
