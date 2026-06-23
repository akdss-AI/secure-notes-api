# Notes API

A secure REST API built with FastAPI and PostgreSQL that allows users to create, manage, update, and delete personal notes.

The project implements JWT Authentication, password hashing, protected routes, and ownership-based access control.

---

## Features

- User Registration
- User Login
- Password Hashing using Passlib (bcrypt)
- JWT Authentication
- Protected Routes
- Create Notes
- View Personal Notes
- Update Personal Notes
- Delete Personal Notes
- User Profile Update
- User Account Deletion
- PostgreSQL Database
- SQLAlchemy ORM

---

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Passlib
- JWT (python-jose)
- Uvicorn

---

## Project Structure

```text
project/
│
├── main.py
├── models.py
├── db.py
├── auth.py
├── .env
├── requirements.txt
└── README.md
```

---

## Environment Variables

Create a `.env` file:

```env
DB_HOST=localhost
DB_NAME=notes_api_db
DB_USER=postgres
DB_PASSWORD=your_password
```

---

## Installation

Clone repository:

```bash
git clone <your-repository-url>
```

Move into project:

```bash
cd notes-api
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run Server

```bash
uvicorn main:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Authentication Flow

1. Register User
2. Login User
3. Receive JWT Token
4. Send JWT Token in Authorization Header

Example:

```text
Bearer <your_token>
```

---

## API Endpoints

### Public Routes

| Method | Endpoint |
|----------|----------|
| POST | /users |
| POST | /login |
| GET | /users |
| GET | /users/{user_id} |

---

### Protected Routes

| Method | Endpoint |
|----------|----------|
| POST | /notes |
| GET | /my-notes |
| PUT | /notes/{note_id} |
| DELETE | /notes/{note_id} |
| PUT | /users |
| DELETE | /users |

---

## Security Features

- Password Hashing
- JWT Authentication
- Authorization Header Validation
- Ownership Verification
- Protected CRUD Operations

---

## Learning Outcomes

Through this project I learned:

- FastAPI Development
- PostgreSQL Integration
- SQLAlchemy ORM
- Password Hashing
- JWT Authentication
- Authorization
- Protected Routes
- Database Relationships
- REST API Design

---

## Author

Aqdas Abbas

Github:
https://github.com/akdss-AI

BS Software Engineering
Virtual University of Pakistan