# Fix Report

The Internal Server Error was caused by a mismatch between the database connection setup and the repository implementation.

## What was fixed:
1.  **Updated `app/db/session.py`**:
    - Changed `create_engine` to `create_async_engine`.
    - Changed `sessionmaker` to `async_sessionmaker`.
    - Added `expire_on_commit=False` for proper async behavior.

2.  **Updated `app/db/dependencies.py`**:
    - Changed `get_db` to an async generator.
    - It now yields an `AsyncSession` using `async with SessionLocal() as db`.

## Why it was failing:
The repository code was using `await db.commit()` and `await db.refresh(db_art)`, which requires an `AsyncSession`. However, the `get_db` dependency was providing a synchronous `Session`, leading to an Internal Server Error when attempting to `await` on non-awaitable synchronous methods.
