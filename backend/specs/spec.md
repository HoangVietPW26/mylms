# LMS Backend — Simple Use Case Spec

## Overview

A simple university Learning Management System (LMS) backend built with Flask + SQLAlchemy (SQLite).

Based on the entity diagram in `simpleclass.png`.

---

## Entities & Relationships

![Simple Use Case Diagram](simpleclass.png)

| Entity | Description |
|--------|-------------|
| **Program** | A university program (e.g. Computer Science) |
| **Class** | A class/cohort within a program (e.g. CS-2024) |
| **Course** | A subject/unit students enroll in (e.g. Algorithms) |
| **Student** | A university student |

### Relationships

| From | To | Type | Description |
|------|----|------|-------------|
| Class | Program | n..1 | Each class belongs to one program |
| Student | Class | n..1 | Each student belongs to one class |
| Student | Program | n..1 | Each student is enrolled in one program |
| Student | Course | n..n | Students enroll in many courses; courses have many students |
| Course | Program | n..n | Courses can belong to many programs |

---

## Project Structure

```
backend/
├── app.py                        # Flask app factory, blueprint registration, DB init
├── config.py                     # Config classes (Dev/Prod), SQLite URI
├── db/
│   └── __init__.py               # SQLAlchemy instance
├── models/
│   ├── program.py                # Program model
│   ├── class_.py                 # Class model (FK → programs)
│   ├── course.py                 # Course model + association tables
│   └── student.py                # Student model (FK → classes, programs)
├── services/
│   ├── program_service.py        # CRUD for programs
│   ├── class_service.py          # CRUD for classes, filter by program
│   ├── course_service.py         # CRUD for courses, assign programs
│   └── student_service.py        # CRUD for students, enroll in courses
└── routes/
    ├── program_routes.py         # /api/programs
    ├── class_routes.py           # /api/classes
    ├── course_routes.py          # /api/courses
    └── student_routes.py         # /api/students
```

---

## API Endpoints

### Programs — `/api/programs`

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/programs/` | List all programs |
| GET | `/api/programs/<id>` | Get a program by ID |
| POST | `/api/programs/` | Create a program |
| PUT | `/api/programs/<id>` | Update a program |
| DELETE | `/api/programs/<id>` | Delete a program |

### Classes — `/api/classes`

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/classes/` | List all classes (filter by `?program_id=`) |
| GET | `/api/classes/<id>` | Get a class by ID |
| POST | `/api/classes/` | Create a class |
| PUT | `/api/classes/<id>` | Update a class |
| DELETE | `/api/classes/<id>` | Delete a class |

### Courses — `/api/courses`

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/courses/` | List all courses (filter by `?program_id=`) |
| GET | `/api/courses/<id>` | Get a course by ID |
| POST | `/api/courses/` | Create a course |
| PUT | `/api/courses/<id>` | Update a course |
| DELETE | `/api/courses/<id>` | Delete a course |
| PUT | `/api/courses/<id>/programs` | Assign programs to a course |

### Students — `/api/students`

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/students/` | List all students (filter by `?class_id=` or `?program_id=`) |
| GET | `/api/students/<id>` | Get a student by ID |
| POST | `/api/students/` | Create a student |
| PUT | `/api/students/<id>` | Update a student |
| DELETE | `/api/students/<id>` | Delete a student |
| PUT | `/api/students/<id>/enroll` | Enroll student in courses (`{ "course_ids": [...] }`) |
| GET | `/api/students/<id>/courses` | List courses a student is enrolled in |

---

## Running the App

```bash
cd backend
source venv/bin/activate
python app.py
```

The SQLite database (`lms.db`) is created automatically on first run.
