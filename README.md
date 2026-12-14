# FastAPI Authentication + RBAC Starter

A minimal FastAPI example with:
- 2 public routes: `GET /` and `POST /login`
- 1 authenticated route: `GET /profile`
- 2 role-protected routes: `GET /admin` and `GET /manager`
- JWT access tokens using **PyJWT** (`import jwt`)

## 1. Create and activate a virtual environment

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows
```powershell
python -m venv .venv
.venv\Scripts\activate
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Configure environment variables

Copy `.env.example` to `.env` and replace `JWT_SECRET` with a long, random secret.

macOS / Linux:
```bash
cp .env.example .env
```

Windows:
```powershell
copy .env.example .env
```

## 4. Start the API

```bash
uvicorn main:app --reload
```

Open Swagger UI at http://127.0.0.1:8000/docs.

## Start PostgreSQL and pgAdmin

Start the database services with Docker Compose:

```bash
docker compose up -d
```

Open pgAdmin at http://localhost:5050 and sign in with `admin@example.com` / `admin`.
When registering a server, use `postgres` as the host, `5432` as the port,
`fastapi_auth` as the maintenance database, and `postgres` / `postgres` for
the username and password. These credentials are for local development only.

## Demo credentials

| Username | Password | Role |
|---|---|---|
| admin | admin123 | admin |
| manager | manager123 | manager |
| john | john123 | user |

In Swagger UI, call `POST /login` using form fields `username` and `password`. Copy the returned access token, click **Authorize**, and enter the token (or `Bearer <token>` if prompted).

## Expected access

| User | `/profile` | `/admin` | `/manager` |
|---|---:|---:|---:|
| admin | 200 | 200 | 403 |
| manager | 200 | 403 | 200 |
| john | 200 | 403 | 403 |

Unauthenticated or invalid-token requests to protected routes return 401.

## Important

This is a learning starter, not production-ready authentication:
- Users are stored in an in-memory dictionary; data resets on restart.
- Demo passwords are for local testing only.
- Use a real database and a strong secret in production.
- This example uses bcrypt through Passlib for password hashing.
- The role is included in the token for demonstration. For production authorization, consider loading the user's current role from the database so role changes take effect immediately.
