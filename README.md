# FastAPI Students API (CSV-based)

A simple FastAPI application that exposes student data stored in a CSV file through REST API endpoints.

---

## Project Structure

```
.
├── app.py
├── students.csv
├── README.md
```

---

## Features

* Load student data from a CSV file
* Expose REST API endpoints using FastAPI
* Filter students by minimum grade
* Fetch a single student by ID
* Automatic request/response validation via Pydantic

---

## CSV Format

The `students.csv` file must contain a header row with the following columns:

```
id,first_name,last_name,grade,class,age
```

Example:

```
1,John,Doe,2.5,A,20
2,Jane,Smith,1.2,B,22
```

Invalid rows (wrong types or missing values) are skipped.

---

## API Endpoints

### Health Check

```
GET /health
```

Response:

```
{
  "status": "ok"
}
```

---

### Get All Students (with optional filter)

```
GET /students?min_grade=2.0
```

Query Parameters:

* `min_grade` (float, optional, default = 1.0)

Response:

```
[
  {
    "id": 1,
    "first_name": "John",
    "last_name": "Doe",
    "average": 2.5,
    "passed": true
  }
]
```

---

### Get Student by ID

```
GET /students/{student_id}
```

Response (200):

```
{
  "id": 1,
  "first_name": "John",
  "last_name": "Doe",
  "average": 2.5,
  "passed": true
}
```

Response (404):

```
{
  "detail": "Student not found"
}
```

---

## Running the Application

1. Install dependencies:

```
pip install fastapi uvicorn
```

2. Start the development server:

```
uvicorn app:app --reload
```

3. Open API documentation:

```
http://127.0.0.1:8000/docs
```



## Notes

* The application uses a CSV file as a data source (no database).
* Each request reloads the CSV file for simplicity.
---
