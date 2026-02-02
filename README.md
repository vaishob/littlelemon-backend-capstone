# Little Lemon Booking System

Welcome to the **Little Lemon Booking System**, a full‑stack web application
designed to manage restaurant reservations and menu data.  Built with
[Django](https://www.djangoproject.com/) and backed by a MySQL database, this
project demonstrates how to combine server‑side rendering with modern API
endpoints and client‑side interactivity.  It was developed as part of the
Back‑End Developer Capstone and is suitable for demonstration to employers.

## Features

* **Dynamic Reservation Form** – Guests can select a date and available
  time slots.  Booked slots are disabled to prevent double bookings, and
  reservations refresh automatically when the date changes.

* **REST‑Style APIs** – The application exposes JSON endpoints for menu
  items (`/api/menu/`) and bookings (`/api/bookings/`).  Clients can create
  new bookings via POST requests and retrieve bookings for a specific date.

* **User Authentication** – Visitors can register, log in and log out using
  the built‑in Django authentication system.  Registration automatically
  signs in the new user and redirects them to the home page.

* **Responsive UI** – The front end is built with HTML and CSS; it
  integrates JavaScript fetch calls to the API so that the page never needs
  to reload when updating the booking data.

* **Unit Tests** – A suite of automated tests verifies API behaviour,
  booking duplication prevention and user registration logic.

* **Deployment Ready** – Configurable to use MySQL in production but also
  compatible with SQLite for local development.  Static assets and
  templates are organised for easy deployment on a typical Django host.

## Running the Project Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/littlelemon-booking.git
   cd littlelemon-booking
   ```

2. **Install dependencies:**
   A `Pipfile` is provided for use with pipenv.  Alternatively, create
   a virtual environment and install Django and mysqlclient:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install django mysqlclient
   ```

3. **Configure the database:**
   Ensure a MySQL server is running and update the `DATABASES` section of
   `littlelemon/settings.py` with your credentials.  For local testing you
   can leave the default SQLite database.

4. **Apply migrations and run tests:**
   ```bash
   python manage.py migrate
   python manage.py test
   ```

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```
   Navigate to `http://127.0.0.1:8000` in your browser.

6. **Explore the API:**
   Use a REST client like Insomnia or Postman to interact with the API.  See
   `Readme.txt` in this repository for paths and examples.

## Licensing

This project is provided for educational purposes as part of a capstone
assessment.  You are welcome to fork and extend it for your own learning
or to demonstrate your skills to potential employers.