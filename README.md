# Hotel Management System

A Django-based Hotel Management System for CSE Python 2026.

## Features
- **Rooms App**: Register and manage rooms with categories, statuses (Available/Not Available), and pricing
- **Guests App**: Register guests with validation (names min 3 chars, alphabets only), assign rooms
- **Payments App**: Record payments (Mobile Money / Cash) with human-readable UGX amounts
- **Reports App**: Dashboard with occupancy stats, revenue breakdown, and recent activity

## Setup

```bash
git clone <repo-url>
cd hotel_management_system
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit http://127.0.0.1:8000

## Project Structure
```
hotel_management_system/
├── rooms/         # Room & Category management
├── guests/        # Guest registration & management
├── payments/      # Payment recording
├── reports/       # Statistics dashboard
├── templates/     # Shared base template + navbar
│   └── includes/navs.html
└── static/css/nav.css  # Custom styles (static files)
```

## Tech Stack
- Django 4.2+
- Bootstrap 5.3
- django-crispy-forms + crispy-bootstrap5
- Font Awesome 6
- SQLite (dev)

## Branches
- `main` - stable
- `feature-rooms` - rooms app
- `feature-guests` - guests app  
- `feature-payments` - payments app
- `feature-reports` - reports app
