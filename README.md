## Database migrations

Run migrations before starting the API:

```bash
alembic upgrade head
uvicorn main:app --reload
```

Create a migration after changing a model:

```bash
alembic revision --autogenerate -m "describe the change"
alembic upgrade head
```

## Authentication

Install the auth dependencies in the same virtual environment used by Uvicorn:

```bash
python -m pip install "pwdlib[bcrypt]" "python-jose[cryptography]"
```

Set these variables outside local testing:

```bash
export AUTH_SECRET_KEY="replace-with-a-long-random-secret"
export AUTH_ALGORITHM="HS256"
export AUTH_ACCESS_TOKEN_EXPIRE_MINUTES="30"
```

Available endpoints:

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
