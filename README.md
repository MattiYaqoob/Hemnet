# Hemnet API

Hemnet is a REST API built with FastAPI for a real estate application. The current implementation provides a health check and user registration backed by PostgreSQL. It validates email addresses, prevents duplicate registrations, and stores passwords as bcrypt hashes.

## Features

- Health check endpoint
- User registration with first name, last name, email address, and optional date of birth
- Duplicate email detection
- Password hashing with bcrypt
- Interactive API documentation through Swagger UI and ReDoc

## Technology

- Python
- FastAPI and Pydantic
- PostgreSQL with psycopg2
- bcrypt

## Requirements

- Python 3.10 or later
- PostgreSQL
- `pip`

## Getting started

### 1. Clone the repository

```bash
git clone <repository-url>
cd Hemnet
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
pip install bcrypt email-validator
```

`bcrypt` and `email-validator` are used by the application but are not currently listed in `requirements.txt`.

### 4. Configure the database

Create a PostgreSQL database and make sure its schema contains the `users` table used by the registration repository. The application expects these columns: `user_id`, `role_id`, `first_name`, `last_name`, `email`, `date_of_birth`, `password_hash`, and `created_at`. The database must also enforce any constraints you need, such as a unique constraint on `email`.

Create a `.env` file in the project root and set the connection values:

```dotenv
DATABASE_NAME=hemnet
DATABASE_USER=postgres
DATABASE_PASSWORD=your_password
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

`DATABASE_NAME` and `DATABASE_PASSWORD` are required. The other settings shown match the application's defaults and can be omitted if those defaults are suitable. Keep `.env` out of version control.

### 5. Start the API

```bash
uvicorn app.main:app --reload
```

The API is available at `http://127.0.0.1:8000` by default.

## API endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/health` | Returns the service health status. |
| `POST` | `/users` | Registers a user. |

### Health check

```bash
curl http://127.0.0.1:8000/health
```

Example response:

```json
{
  "status": "ok"
}
```

### Register a user

```bash
curl -X POST http://127.0.0.1:8000/users \
  -H 'Content-Type: application/json' \
  -d '{
    "first_name": "Sam",
    "last_name": "Example",
    "email": "sam@example.com",
    "date_of_birth": "1995-06-15",
    "password": "choose-a-password"
  }'
```

`date_of_birth` is optional and must use the ISO date format `YYYY-MM-DD`. First and last names must contain between 1 and 15 characters. The email must be valid.

A successful request returns `201 Created` with the created user's public fields. The password and password hash are not included in the response. A request using an email address that already exists returns `409 Conflict`.

## API documentation

When the server is running, open:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Project structure

```text
app/
├── api/                 # API router composition and health endpoint
├── core/                # Application settings
├── database/            # PostgreSQL connection setup
├── repositories/        # Database queries
├── routers/             # HTTP route handlers
├── schemas/             # Pydantic request and response models
├── services/            # Registration business logic
├── utils/               # Password hashing helpers
└── main.py              # FastAPI application factory and app instance
scripts/
└── check_db.py          # Database connection and roles-table check
```

## Database helper

The optional database check script connects using the same `.env` settings and queries the current database, current user, and `roles` table:

```bash
python scripts/check_db.py
```

The `roles` table must exist for this helper to complete successfully.
