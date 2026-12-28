from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI(title="Student Management API", version="1.0")


@app.get("/")
def root():
    return {
        "message": "Student Management API is running",
        "docs": "/docs",
        "endpoints": {
            "students": "/students",
            "student_by_roll_no": "/students/{roll_no}",
        },
    }

# Student data model
class Student(BaseModel):
    roll_no: int
    name: str
    department: str
    cgpa: float

# In-memory database (sample data ke saath)
students: Dict[int, Student] = {
    101: Student(roll_no=101, name="Ali Ahmed", department="CS", cgpa=3.5),
    102: Student(roll_no=102, name="Sara Khan", department="SE", cgpa=3.8),
}

# 1. GET all students
@app.get("/students")
def get_all_students():
    return list(students.values())

# 2. GET single student by roll_no
@app.get("/students/{roll_no}")
def get_student(roll_no: int):
    if roll_no not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    return students[roll_no]

# 3. POST create new student
@app.post("/students", status_code=201)
def create_student(student: Student):
    if student.roll_no in students:
        raise HTTPException(status_code=400, detail="Roll number already exists")
    students[student.roll_no] = student
    return {"message": "Student added successfully", "data": student}

# 4. PUT update existing student
@app.put("/students/{roll_no}")
def update_student(roll_no: int, updated_student: Student):
    if roll_no not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    students[roll_no] = updated_student
    return {"message": "Student updated successfully", "data": updated_student}

# 5. DELETE a student
@app.delete("/students/{roll_no}")
def delete_student(roll_no: int):
    if roll_no not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    deleted = students.pop(roll_no)
    return {"message": "Student deleted successfully", "data": deleted}