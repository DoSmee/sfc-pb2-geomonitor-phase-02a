# GeoMonitor

A Python application that tracks earthquake activity using live data from the U.S. Geological Survey.

## Project Structure

```
geomonitor/
├── client/     ← CLI application (perfected Phase I — your reference)
└── api/        ← Django API (you build this!)
```

This is a **monorepo** — the client and API live side by side. They communicate
over HTTP: the client sends requests to `http://localhost:8000`, and the Django
API responds.

**You'll need two terminal windows** when working:
- Terminal 1: Run the Django dev server (`cd api && python manage.py runserver`)
- Terminal 2: Run the client (`cd client && python main.py`)

## Getting Started

1. Start with `api/README.md` for setup instructions.
2. Explore `client/` to see how the perfected Phase I client works.
3. Open `api/data/geomonitor.json` to see the data your API will serve.
