# Movie Ticket Booker

A basic Flask CRUD web application for managing movie ticket bookings with a clean, modern UI.

## Features

- Create booking records
- View all bookings in a searchable dashboard
- View booking details
- Edit existing bookings
- Delete bookings
- SQLite database auto-creation on startup

## Project Structure

```text
parihar/
  app/
    static/
      css/
        styles.css
      js/
        app.js
    templates/
      base.html
      index.html
      create_booking.html
      edit_booking.html
      view_booking.html
    __init__.py
    models.py
    routes.py
  .gitignore
  requirements.txt
  run.py
  README.md
```

## Setup and Run

1. Create and activate a virtual environment:

   Windows PowerShell:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Start the app:

   ```powershell
   python run.py
   ```

4. Open your browser at:

   ```text
   http://127.0.0.1:5000
   ```

## Notes

- The SQLite database file is created automatically as movie_ticket_booker.db.
- You can customize Flask secret key and database URL via environment variables:
  - SECRET_KEY
  - DATABASE_URL
