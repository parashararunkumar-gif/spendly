# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Spendly** — A personal expense tracking web application built with Flask. The app allows users to register, log in, track expenses by category, and view spending patterns through dashboard visuals.

## Tech Stack

- **Backend**: Flask 3.1.3 (Python)
- **Database**: SQLite (via `database/db.py`)
- **Frontend**: Jinja2 templates, vanilla JavaScript, CSS3
- **Testing**: pytest 8.3.5, pytest-flask 1.3.0
- **Server**: Runs on port 5001 in debug mode

## Project Structure

```
EXPENSE-TRACKER/
├── app.py                  # Main Flask app — routes defined here
├── requirements.txt        # Dependencies
├── database/
│   ├── __init__.py         # Database module exports
│   └── db.py               # SQLite connection/setup (student implementation)
├── templates/
│   ├── base.html           # Base template with navbar/footer
│   ├── landing.html        # Marketing landing page
│   ├── register.html       # User registration form
│   ├── login.html          # User login form
│   ├── terms.html          # Terms and Conditions page
│   └── privacy.html        # Privacy Policy page
└── static/
    ├── css/
    │   ├── style.css       # Base CSS (variables, components)
    │   └── landing.css     # Landing page specific styles
    └── js/
        └── main.js         # Base JavaScript (student additions)
```

## Key Architecture Points

1. **Theming**: CSS variables in `style.css` define a cohesive color system (--accent: #1a472a, --accent-2: #c17f24, etc.)

2. **Route Status** (from app.py):
   - **Active**: `/`, `/register`, `/login`, `/terms`, `/privacy`
   - **Placeholder** (student implementations needed): `/logout`, `/profile`, `/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete`

3. **Database**: Uses `get_db()` for connections with `row_factory` and foreign keys enabled; `init_db()` for schema creation; `seed_db()` for development data

4. **Frontend**: Template inheritance via `{% extends "base.html" %}`; static assets loaded via `url_for('static', ...)`; landing page includes a video modal for "See how it works"

## Common Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the development server
python app.py

# Run tests
pytest
```

## Current State

The project is a work-in-progress skeleton. Placeholder routes return instructional messages like `"Logout — coming in Step 3"` indicating next implementation steps. Students are expected to implement database, authentication, and expense CRUD operations progressively.
