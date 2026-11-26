
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from datetime import datetime
from fastapi import Form
import os
import sqlite3
from pathlib import Path

# Keep the database path configurable for local development and deployment.
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = Path(os.getenv("CONTACT_DATABASE_PATH", str(BASE_DIR / "contact_messages.db"))).expanduser()
if not DATABASE_PATH.is_absolute():
    DATABASE_PATH = BASE_DIR / DATABASE_PATH

def initialize_database():
    """Create the contact message table if it does not already exist."""
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS contact_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

initialize_database()

# Create FastAPI application
app = FastAPI()


@app.on_event("startup")
async def startup():
    initialize_database()

# Mount static files
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

# Configure Jinja2 templates
templates = Jinja2Templates(directory=BASE_DIR / "templates")

@app.get("/")
async def home(request: Request):
    status = request.query_params.get("status")
    theme = request.cookies.get("theme","light")
    current_year = datetime.now().year

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "theme":theme,
            "current_year": current_year,
            "status": status
        }
    )

# Theme Toggle Route
@app.post("/set-theme")
async def set_theme(request: Request):

    current_theme = request.cookies.get("theme", "light")

     # Switch to the opposite theme
    new_theme = "dark" if current_theme == "light" else "light"

    # Get the previous page URL
    referer = request.headers.get("referer")

    # Redirect back to the previous page
    response = RedirectResponse(
        url=referer or "/",
        status_code=303
    )
    # Save the new theme in a cookie
    response.set_cookie(
        key="theme",
        value=new_theme,
        max_age=2592000,
    )
    return response

# Contact Form Route
@app.post("/contact")
async def contact(
    name: str = Form(...),
    email: str = Form(...),
    message: str = Form(...)
):
    
    # Validate form data
    if (
        len(name.strip()) < 2
        or "@" not in email
        or "." not in email
        or len(message.strip()) < 10
    ):
        return RedirectResponse(
            url="/?status=error#contact",
            status_code=303
        )

    # Save the validated message in SQLite.
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            "INSERT INTO contact_messages (name, email, message) VALUES (?, ?, ?)",
            (name.strip(), email.strip(), message.strip()),
        )

    # Redirect after successful submission
    return RedirectResponse(
        url="/?status=success#contact",
        status_code=303
    )
