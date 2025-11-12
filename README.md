# RideHub — Car & Bike Showroom (car_bike_project)

**RideHub** is a Django-based Cars & Bikes showroom web application (Dark premium theme).
This package contains a ready-to-use Django project scaffold with backend models, admin, templates, and a booking flow.

**Developed by Aishwarya**

---

## What is included
- `vehicles` app: Vehicle model, list/detail views, templates
- `bookings` app: Booking model and booking form
- Admin configurations for both apps
- Templates with Bootstrap 5 and dark luxury theme
- Static CSS
- `manage.py`, project settings, and URLs

---

## Quick setup (Windows / PowerShell)

1. Create and activate virtual environment:
```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install Django:
```powershell
pip install django pillow
```

3. From project root (where `manage.py` is located):
```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

4. Open in browser:
- `http://127.0.0.1:8000/` — Home
- `http://127.0.0.1:8000/admin/` — Admin panel

---

## Notes
- Media uploads (vehicle images) are stored in `/media/vehicles/` while running in DEBUG mode.
- Replace `SECRET_KEY` in `car_bike_project/settings.py` with a secure key before deploying.
- For production, set `DEBUG = False` and configure allowed hosts, static files, and a real database.

