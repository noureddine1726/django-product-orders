# Django Product Orders

A Django project for browsing and searching products, viewing product ingredients, and managing orders.

## Features

- List products
- Search products by name or ingredient
- Create, list, edit, and delete orders
- Django admin interface

## Requirements

- Python
- Django

## Setup

Run these commands from the project directory in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Django
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in your browser.

To create an administrator account for the Django admin, run:

```powershell
python manage.py createsuperuser
```

Then visit <http://127.0.0.1:8000/admin/>.

## Routes

| Path | Description |
| --- | --- |
| `/list_produits/` | List products |
| `/search_product/` | Search products by name or ingredient |
| `/commander/` | Create an order |
| `/commandes/` | List orders |
| `/commandes/edit/<id>/` | Edit an order |
| `/commandes/delete/<id>/` | Delete an order |

## Configuration

The Django secret key can be supplied through the `DJANGO_SECRET_KEY` environment variable. Set a unique secret key, turn off `DEBUG`, and configure `ALLOWED_HOSTS` before deploying. The SQLite database is created locally by migrations and is not included in Git.
