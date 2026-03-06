
---

# YAlembic.md

## Database Migration Guide using Alembic

This document explains why we use **Alembic**, how it is configured in this project, and how to use it when the database schema changes.

---

# 1. Why We Use Alembic

In backend applications, database structure changes over time.

Example:

Initial table:

```
art
 ├── id
 ├── artname
 ├── artist
 ├── price
 └── image
```

Later we may want to add:

```
description
created_at
updated_at
```

If we modify the database manually:

* Changes are not tracked
* Team members may have different database schemas
* Production deployments become risky
* Rollbacks are difficult

Alembic solves this problem by providing **version-controlled database migrations**.

It works together with **SQLAlchemy** to automatically generate database schema changes from models.

---

# 2. What Alembic Provides

Alembic allows us to:

* Track database schema history
* Automatically generate migrations
* Apply schema updates safely
* Roll back database changes
* Keep development and production databases synchronized

Each schema change becomes a **migration file**.

Example:

```
alembic/
 └── versions/
      ├── d165e06d5403_create_art_table.py
      ├── 92ab3c_add_description.py
      └── 7ac21f_add_created_at.py
```

Each file represents one database change.

---

# 3. Installing Alembic

In this project we installed Alembic using **uv**.

```
uv add alembic
```

Required dependencies for our database:

```
uv add sqlalchemy
uv add asyncpg
```

---

# 4. Initial Alembic Setup

Initialize Alembic inside the project:

```
uv run alembic init alembic
```

This creates:

```
alembic/
 ├── versions/
 ├── env.py
 ├── script.py.mako
 └── README
```

And also creates:

```
alembic.ini
```

---

# 5. Configure Database Connection

We connect Alembic to our **PostgreSQL** database.

Example database URL:

```
postgresql+asyncpg://username:password@localhost:5432/artgalleryfastapi
```

This URL is usually stored inside:

```
app/core/config.py
```

Alembic's `env.py` is modified to load our project's SQLAlchemy Base metadata.

Example:

```
from app.db.base import Base
target_metadata = Base.metadata
```

This allows Alembic to detect model changes automatically.

---

# 6. Creating the First Migration

After creating a model, we generate a migration.

Example model:

```
class Art(Base):
    __tablename__ = "art"

    id = mapped_column(primary_key=True)
    artname = mapped_column(String(100))
    artist = mapped_column(String(100))
    price = mapped_column(Integer)
```

Generate migration:

```
uv run alembic revision --autogenerate -m "create art table"
```

Alembic compares:

```
models ↔ database
```

Then generates a migration file.

Example output:

```
Detected added table 'art'
```

Migration file will appear in:

```
alembic/versions/
```

---

# 7. Applying the Migration

To create the table in the database:

```
uv run alembic upgrade head
```

This applies all migrations up to the latest version.

---

# 8. Workflow When Models Change

Whenever a model changes, follow this workflow.

Step 1 — Update the model

Example:

```
description = mapped_column(String(255))
```

Step 2 — Generate migration

```
uv run alembic revision --autogenerate -m "add description field"
```

Step 3 — Apply migration

```
uv run alembic upgrade head
```

---

# 9. Rolling Back a Migration

If a migration causes problems, it can be reverted.

Rollback one migration:

```
uv run alembic downgrade -1
```

Rollback to a specific version:

```
uv run alembic downgrade <revision_id>
```

---

# 10. Viewing Migration History

See migration history:

```
uv run alembic history
```

Show current database version:

```
uv run alembic current
```

---

# 11. Best Practices

Always follow these rules:

1. Never edit the database manually.
2. Always create migrations for schema changes.
3. Review generated migrations before applying them.
4. Commit migration files to version control.
5. Run migrations before deploying the application.

---

# 12. Typical Development Workflow

```
1. Update SQLAlchemy models
2. Generate migration
3. Review migration file
4. Run upgrade
5. Commit migration
```

Commands:

```
uv run alembic revision --autogenerate -m "message"
uv run alembic upgrade head
```

---

# 13. Production Deployment

In production deployment:

```
alembic upgrade head
```

This ensures the production database schema matches the application models.

---If you want, I can also give you **another VERY useful doc** for your backend project:

```
YBackendArchitecture.md
```

This will explain **models → schemas → repositories → services → routes** flow (the architecture you are building now).
Most developers take **months** to understand that structure clearly.


# Summary

Alembic is used to manage database schema changes safely in **FastAPI** applications.

It provides:

* version-controlled migrations
* automatic schema updates
* rollback capability
* safe production deployments

Using Alembic ensures the database remains synchronized with the **SQLAlchemy** models.

---
