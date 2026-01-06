# Furniture Store (Django)

Short instructions to run this project locally or with Docker Compose.
**Option A — Run with Docker Compose (recommended)**

1. Change into the `app` directory (where `docker-compose.yaml` lives):

   - PowerShell / Bash:
     `cd app`

2. Build and start services:

   - Build (optional, use when you changed Dockerfiles):
     `docker compose build --no-cache`

   - Start (detached):
     `docker compose up -d`

3. Run migrations, create a superuser, and collect static files inside the `web` container:

   - Migrate:
     `docker compose exec web python manage.py migrate`

   - Create an admin user (interactive):
     `docker compose exec web python manage.py createsuperuser`

   - Collect static files:
     `docker compose exec web python manage.py collectstatic --noinput`

4. View logs:

   `docker compose logs -f web`

5. Stop and remove containers when finished:

   `docker compose down`

**Option B — Local virtual environment (dev)**

1. Change into the `app` directory:

   `cd app`

2. Create and activate a virtual environment:

   - PowerShell:
     `python -m venv .venv`
     `.\.venv\Scripts\Activate.ps1`

   - CMD (Windows):
     `.venv\Scripts\activate.bat`

   - Bash / WSL / macOS:
     `python -m venv .venv`
     `source .venv/bin/activate`

3. Install Python dependencies:

   `pip install -r requirements.txt` # Note: You have to use psycopg2 instead of psycopg2-binary

4. Configure environment variables if required (create a `.env` file or export variables). Check `app/settings.py` or `docker-compose.yaml` for required variables.

5. Run migrations, create superuser, collect static files, and start the dev server:

   `python manage.py migrate`

   `python manage.py createsuperuser`

   `python manage.py collectstatic --noinput`

   `python manage.py runserver`
