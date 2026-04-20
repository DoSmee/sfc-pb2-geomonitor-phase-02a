# GeoMonitor API — Phase II

Your Django API backed by a real database (not a JSON file).

## Setup

```bash
cd api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Create the Django Project

```bash
django-admin startproject geomonitor_api .
python manage.py startapp events
```

Register the app in `geomonitor_api/settings.py`:

```python
INSTALLED_APPS = [
    # ... existing apps ...
    'events',
]
```

## Define Your Model, Then Migrate

After defining your Event model in `events/models.py`:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Seed the Database

After building your seed management command:

```bash
python manage.py seed_events
```

## Run the Dev Server

```bash
python manage.py runserver
```

## The Seed Data File

`data/geomonitor.json` contains earthquake event data derived from real USGS records.
Your management command reads this file **once** to populate the database. The API
itself reads from and writes to the **database**, not the JSON file.

## Running Tests

```bash
pytest
```
