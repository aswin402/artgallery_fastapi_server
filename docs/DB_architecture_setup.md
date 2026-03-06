# Backend Architecture Setup Documentation

This document describes the database architecture and backend layers implemented in the project.

---

# 1️⃣ Database Configuration

## 📁 app/db/session.py

### Purpose:
Creates the SQLAlchemy engine and database session factory.

### What We Implemented:
- Connected to PostgreSQL using `DATABASE_URL`
- Created SQLAlchemy engine
- Created `SessionLocal` using `sessionmaker`

### Why It’s Important:
- Manages database connection
- Provides session object for executing queries
- Ensures controlled DB interaction

---

## 📁 app/db/dependencies.py

### Purpose:
Provides database session using FastAPI Dependency Injection.

### What We Implemented:
- `get_db()` function
- Yields database session per request
- Automatically closes session after request

### Why It’s Important:
- Prevents connection leaks
- Ensures one DB session per request
- Production-standard session handling

---

# 2️⃣ Database Model Layer

## 📁 app/models/art.py

### Purpose:
Defines database table structure using SQLAlchemy ORM.

### Art Model Fields:
- `id` → Primary Key
- `artname` → String(100), Required
- `artist` → String(100), Required
- `price` → Integer, Required
- `image` → String(100), Required

### Why It’s Important:
- Maps Python class to database table
- Defines schema at DB level
- Used by SQLAlchemy to perform CRUD operations

---

# 3️⃣ Schema Layer (Validation Layer)

## 📁 app/schemas/art_schema.py

### Purpose:
Defines request and response validation using Pydantic.

### Schemas Implemented:

## 🔹 ArtCreate
Used for creating new art.

Validations:
- `artname` → Minimum 2 characters
- `artist` → Minimum 2 characters
- `price` → Must be greater than 0
- `imageUrl` → Optional valid URL

---

## 🔹 ArtUpdate
Used for updating art.

- All fields optional
- Uses `exclude_unset=True` for partial updates

---

## 🔹 ArtIdSchema
- Validates positive integer ID

### Why It’s Important:
- Validates incoming request body
- Automatically returns 422 if validation fails
- Ensures clean and safe API input

---

# 4️⃣ Repository Layer (Database Access Layer)

## 📁 app/repositories/art_repository.py

### Purpose:
Handles all database operations related to Art.

### Implemented Methods:

- `create()` → Insert new art into DB
- `get_all()` → Fetch all art records
- `get_by_id()` → Fetch single art by ID
- `update()` → Update existing art
- `delete()` → Delete art record

### Key Concepts Used:

- `model_dump()` (Pydantic v2)
- `exclude_unset=True` (for partial updates)
- Session commit & refresh pattern

### Why Repository Layer?

- Separates database logic from business logic
- Keeps service layer clean
- Makes testing easier
- Follows Clean Architecture principles

---

# 🧱 Current Architecture Flow

Client Request
    ↓
Routes (API Layer)
    ↓
Service Layer (Business Logic)
    ↓
Repository Layer (Database Logic)
    ↓
PostgreSQL Database

---

# ✅ What We Have Completed So Far

✔ Database connection setup  
✔ Session management  
✔ Dependency injection for DB  
✔ SQLAlchemy model  
✔ Pydantic validation schemas  
✔ Repository CRUD operations  

---

# 🚀 Next Step

Implement:

- Service Layer (Business Logic)
- Custom Exceptions
- Routes Layer
- Global Exception Handling

---

# 📌 Architecture Pattern Used

Clean Architecture Pattern with Layered Separation:

- API Layer
- Application Layer
- Data Access Layer
- Database Layer

This structure is scalable and production-ready.