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

## System overview

The application is organized into API routes, services, SQLAlchemy models, and
Pydantic schemas. Requests enter through FastAPI routers, services apply the
business rules, and SQLAlchemy persists data in PostgreSQL.

```mermaid
flowchart TD
	Client[HTTP client] --> FastAPI[FastAPI application]
	FastAPI --> Router[API v1 routers]
	Router --> Auth[Auth routes]
	Router --> CRUD[CRUD routes]
	Auth --> AuthService[Auth service]
	CRUD --> Services[Entity services]
	AuthService --> Security[Password hashing and JWT]
	Services --> Session[SQLAlchemy session]
	Security --> Users[(Users table)]
	Session --> PostgreSQL[(PostgreSQL database)]
	Users --> PostgreSQL
```

## Registration and login flow

Registration stores a bcrypt password hash, never the plain-text password.
Login verifies the hash and returns a signed JWT containing the user subject,
email, and expiration time.

```mermaid
sequenceDiagram
	participant Client
	participant API as Auth API
	participant Service as Auth service
	participant DB as PostgreSQL

	Client->>API: POST /api/v1/auth/register
	API->>Service: Validate profile and password
	Service->>DB: Check email uniqueness
	Service->>Service: Hash password with bcrypt
	Service->>DB: Insert user and password_hash
	DB-->>Service: Created user
	Service-->>API: Safe user response
	API-->>Client: 201 Created

	Client->>API: POST /api/v1/auth/login
	API->>Service: Validate email and password
	Service->>DB: Find active user
	DB-->>Service: User and password_hash
	Service->>Service: Verify bcrypt hash
	Service->>Service: Create signed JWT
	Service-->>API: Access token
	API-->>Client: 200 OK
```

## CRUD request flow

All resource routes use the same path through the service layer. Missing
records return `404`; invalid references or business validation return `400`;
unique conflicts such as duplicate registration emails return `409`.

```mermaid
flowchart LR
	Request[HTTP request] --> Validation[Pydantic validation]
	Validation --> Dependency[Database session dependency]
	Dependency --> Service[Resource service]
	Service --> Query[SQLAlchemy query]
	Query --> Database[(PostgreSQL)]
	Database --> Commit[Commit and refresh]
	Commit --> Response[Response schema]
	Response --> Client[HTTP response]
```

## Migration flow

Alembic owns database schema changes. The application does not create tables
automatically during FastAPI startup.

```mermaid
flowchart TD
	ModelChange[Change SQLAlchemy model] --> Generate[alembic revision --autogenerate]
	Generate --> Review[Review migration file]
	Review --> Upgrade[alembic upgrade head]
	Upgrade --> Database[(PostgreSQL schema)]
	Database --> Start[uvicorn main:app --reload]
```

## Project structure

```text
app/
├── api/
│   ├── routes/
│   │   └── routes.py              # Aggregates /api/v1 routers
│   └── v1/
│       ├── _utils.py              # Shared HTTP error helpers
│       ├── appointment.py         # Appointment CRUD routes
│       ├── auth.py                # Registration and login routes
│       ├── hospital.py            # Hospital CRUD routes
│       ├── role.py                # Role CRUD routes
│       ├── school.py              # School CRUD routes
│       ├── shift.py               # Shift CRUD routes
│       └── user.py                # User CRUD routes
├── core/
│   ├── database.py                # Engine, sessions, and declarative Base
│   └── security.py                # Bcrypt and JWT helpers
├── models/                        # SQLAlchemy ORM models
├── schemas/                       # Pydantic request and response schemas
└── services/                      # Business and persistence operations
migrations/
├── env.py                         # Alembic metadata and database setup
└── versions/                      # Versioned schema migrations
main.py                            # FastAPI application entry point
alembic.ini                        # Alembic configuration
requirements.txt                   # Python dependencies
```

## Current authorization scope

JWTs are issued during login, but the current testing API does not require a
Bearer token for resource routes. Role-based access control and protected route
dependencies are intentionally not enabled yet.
