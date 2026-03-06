# Database Connection Setup (Async FastAPI + PostgreSQL + SQLAlchemy 2.0 + Alembic)

This document explains everything that was configured to successfully connect FastAPI with PostgreSQL using Async SQLAlchemy 2.0 and Alembic for migrations.

---

# 1️⃣ Environment Configuration

## Installed Dependencies

We installed the following core backend dependencies:

* fastapi
* uvicorn[standard]
* sqlalchemy>=2.0
* asyncpg
* alembic
* pydantic-settings
* python-dotenv
* structlog (optional for logging)

---

## .env Configuration

Created a `.env` file in the project root:

```
DATABASE_URL=postgresql+asyncpg://postgres:YOUR_PASSWORD@localhost:5432/artgalleryfastapi
ENVIRONMENT=development
LOG_LEVEL=INFO
```

Important:

* Must use `postgresql+asyncpg://` for async support
* Database must exist before running Alembic

---

# 2️⃣ Settings Management (Pydantic Settings)

Created `app/core/config.py`:

```python
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "FastAPI App"
    environment: str = "development"
    log_level: str = "INFO"

    database_url: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

settings = Settings()
```

Purpose:

* Loads environment variables automatically
* Provides strongly typed configuration
* Central place for app configuration

---

# 3️⃣ Database Base Setup (SQLAlchemy 2.0 Style)

Created `app/db/base.py`:

```python
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass
```

This is the base class for all ORM models.

---

# 4️⃣ Model Creation

Created `app/models/art.py`:

```python
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

class Art(Base):
    __tablename__ = "art"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    artname: Mapped[str] = mapped_column(String(100))
    artist: Mapped[str] = mapped_column(String(100))
    price: Mapped[int] = mapped_column(Integer)
    image: Mapped[str] = mapped_column(String(100))
```

Uses SQLAlchemy 2.0 typed ORM syntax.

---

# 5️⃣ Metadata Registration for Alembic

Created `app/db/base_class.py`:

```python
from app.db.base import Base
from app.models.art import Art

__all__ = ["Base", "Art"]
```

Purpose:

* Ensures all models are imported
* Makes metadata visible to Alembic

---

# 6️⃣ Alembic Initialization

Initialized Alembic:

```bash
alembic init alembic
```

This created:

* alembic.ini
* alembic/env.py
* alembic/versions/

---

# 7️⃣ Async Alembic Configuration

Modified `alembic/env.py` to support Async SQLAlchemy.

Key changes:

* Imported settings
* Set `target_metadata = Base.metadata`
* Used `async_engine_from_config`
* Used `await connection.run_sync()`

Important structure:

* Offline mode uses `settings.database_url`
* Online mode creates async engine
* Uses `asyncio.run()`

This enables:

* Async database connection
* Autogenerate support
* Production-ready migration flow

---

# 8️⃣ Database Creation (Manual Step)

Before running migrations, created database manually:

```
psql -U postgres
CREATE DATABASE artgalleryfastapi;
```

Alembic cannot create databases — only tables.

---

# 9️⃣ Generate First Migration

Command used:

```
uv run alembic revision --autogenerate -m "create art table"
```

Result:

* Detected new table `art`
* Detected index `ix_art_id`
* Generated migration file in `alembic/versions/`

---

# 🔟 Apply Migration

```
uv run alembic upgrade head
```

Result:

* Created `art` table
* Created `alembic_version` table

---

# Final Architecture Achieved

We now have:

* Async SQLAlchemy 2.0
* PostgreSQL connection
* Pydantic settings configuration
* Proper metadata registration
* Async Alembic migration setup
* First migration successfully applied

---

# Current Backend Stack

* FastAPI
* PostgreSQL
* SQLAlchemy 2.0 (Async)
* asyncpg
* Alembic (Async migrations)
* Pydantic Settings
* uv package runner

---

