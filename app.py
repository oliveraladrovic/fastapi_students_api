import os
import csv
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from typing import List

app = FastAPI()

BASE_DIR = os.path.dirname(__file__)
INPUT_FILE = "students.csv"

class StudentOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    average: float
    passed: bool

def map_student(student):
    return {
        "id": student["id"],
        "first_name": student["first_name"],
        "last_name": student["last_name"],
        "average": student["grade"],
        "passed": student["grade"] >= 1.5
    }

def load_students_from_csv():
    path = os.path.join(BASE_DIR, INPUT_FILE)
    try:
        students= []
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames:
                print(f"{INPUT_FILE} file is empty or has no header row.")
                return []
            for student in reader:
                try:
                    s = {
                        "id": int(student["id"]),
                        "first_name": student["first_name"],
                        "last_name": student["last_name"],
                        "grade": float(student["grade"]),
                        "class": student["class"],
                        "age": float(student["age"])
                    }
                except ValueError:
                    continue
                students.append(s)
            return students
    except FileNotFoundError:
        print(f"{path} not found.")
        return []

@app.get("/students", response_model=List[StudentOut])
def get_students(min_grade: float = 1.0):
    students = load_students_from_csv()
    return [
        map_student(s) for s in students
        if s["grade"] >= min_grade
    ]

@app.get("/students/{student_id}", response_model=StudentOut)
def get_student_by_id(student_id: int):
    students = load_students_from_csv()
    student = None
    for s in students:
        if s["id"] == student_id:
            student = map_student(s)
            break
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student
    
@app.get("/health")
def get_health():
    return {"status": "ok"}