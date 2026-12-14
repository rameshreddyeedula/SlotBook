# SlotBook – Appointment Booking Management System

<p align="center">
  <img src="assets/slotbook-banner.svg" alt="SlotBook appointment management system banner" width="100%" />
</p>

A Django appointment booking website. Users can register, log in, browse services, book appointments, and view or manage their own bookings.

## Live Demo

**Deployed website:** https://slotbook-s5s1.onrender.com

- [Open SlotBook](https://slotbook-s5s1.onrender.com)
- [Register](https://slotbook-s5s1.onrender.com/accounts/register/)
- [Login](https://slotbook-s5s1.onrender.com/accounts/login/)

## Features
- Public user registration and login
- Secure password hashing using Django authentication
- Dashboard and service listings
- Book, view, reschedule and cancel appointments
- Each user can view and manage only their own appointments
- Prevents duplicate active bookings for the same service, date and time
- Django REST Framework appointment API

## Tech Stack
- Python
- Django
- Django REST Framework
- HTML, CSS and JavaScript
- SQLite for local development
- Gunicorn and WhiteNoise for deployment
- Render for hosting

## Run on Windows (VS Code terminal)

Open the extracted `SlotBook` folder in VS Code. In PowerShell:

```powershell
python -m venv venv
.\\venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_services
python manage.py runserver
```

If PowerShell blocks activation, run this once in the same terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\\venv\\Scripts\\Activate.ps1
```

Open http://127.0.0.1:8000/ and choose **Create an account**.

## Account usage
1. Open http://127.0.0.1:8000/accounts/register/ to create an account.
2. After registration, SlotBook signs you in and opens your dashboard.
3. Later, use http://127.0.0.1:8000/accounts/login/ with the username and password you registered.
4. Log out using the navigation bar.

There is no hardcoded demo username or password, and no demo-user creation command. `seed_services` creates only sample services; it does not create an account.

## Django admin
To create an administrator account for the Django admin panel, run:

```powershell
python manage.py createsuperuser
```

Visit http://127.0.0.1:8000/admin/.

## REST API
After logging in, open:
- http://127.0.0.1:8000/api/appointments/

The API is protected by Django REST Framework authentication and returns only the signed-in user's appointments.

## Deployment notes
- The Render service uses environment variables for deployment settings and serves static files through WhiteNoise.
- The current deployment uses SQLite without persistent storage. Data may be lost when the service restarts or is redeployed. Use a persistent database for production use.
