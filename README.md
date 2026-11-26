# Portfolio Website

A personal portfolio website built with FastAPI, Jinja2, and vanilla CSS. The application showcases a developer profile, skills, projects, and a contact form with client-side theme switching.

## Overview

This project presents Kousalya Banda's portfolio in a clean single-page layout. It includes:

- A responsive landing section with profile intro
- About and skills sections
- Project cards with GitHub links
- A contact form for message submission
- Light/dark theme toggle using cookies

## Tech Stack

- Python 3
- FastAPI
- Jinja2 Templates
- HTML5 + CSS3
- Static assets under `static/`

## Project Structure

- `main.py` — FastAPI app and route handlers
- `templates/` — HTML templates
- `static/css/` — stylesheet
- `static/images/` — profile and image assets
- `requirements.txt` — dependencies

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:

   ```bash
   uvicorn main:app --reload
   ```

4. Open the app in a browser at:

   ```text
   http://127.0.0.1:8000/
   ```

## Features

- `GET /` renders the portfolio home page
- `POST /set-theme` toggles the user theme and stores it in a cookie
- `POST /contact` validates the submitted data and redirects with success/error status
- Valid contact submissions are saved in a local SQLite database

## Notes

- Form validation checks name length, email format, and message length before accepting a message.
- Contact submissions are stored in `contact_messages.db` in the project directory by default. Set `CONTACT_DATABASE_PATH` to use a different database file path.
- The `contact_messages` table stores the sender's name, email, message, and submission time.
- The theme preference persists across requests using a cookie.
