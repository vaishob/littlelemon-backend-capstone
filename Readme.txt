Little Lemon Capstone Project – API Endpoints
============================================

This project exposes a number of API endpoints that you can test using a REST
client such as Insomnia or Postman.  All endpoints are relative to the
development server root (e.g. `http://127.0.0.1:8000`).

API Paths to Test
-----------------

* `/api/menu/` – **GET** returns a JSON array containing all menu items.

* `/api/bookings/` – **GET** accepts an optional query parameter `date` (in
  `YYYY-MM-DD` format) and returns a JSON array of bookings for that date.
  When no date is supplied the current date is used.

  – **POST** accepts a JSON payload with the keys `first_name`,
  `reservation_date` (YYYY-MM-DD) and `reservation_slot` (integer hour between
  10 and 20).  If no conflicting booking exists for the given date and slot a
  new booking is created and returned in the subsequent `GET` response.
  Duplicate requests for the same date/slot combination return an error
  response.

* `/bookings?date=YYYY-MM-DD` – Returns the same JSON booking data as
  `/api/bookings/` but is rendered inside an HTML template for display in
  the browser.  This endpoint can be used to verify that bookings are being
  stored and retrieved correctly.

* `/register/` – Presents a registration form.  Submitting the form (via
  the browser) creates a new user account and logs the user in.

* `/login/` and `/logout/` – Standard authentication views provided by
  Django.  These pages allow you to log in and out using your registered
  credentials.

Usage Notes
-----------

1. Ensure that your database settings in `settings.py` point to a running
   MySQL instance and that you have run `python manage.py migrate` to create
   the necessary tables.
2. To exercise the booking API, issue a `POST` request with a JSON body like
   `{"first_name": "Alice", "reservation_date": "2023-12-25",
   "reservation_slot": 12}` to `/api/bookings/` and then fetch the same
   date via a `GET` request.
3. You can create an account via `/register/` and then log in via `/login/`.
4. If you are using CSRF protection with a REST client you may need to
   disable the CSRF middleware or supply the CSRF token manually; the
   endpoints here are decorated with `@csrf_exempt` where appropriate for
   ease of testing.