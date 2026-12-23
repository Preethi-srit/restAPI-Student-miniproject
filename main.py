
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Student model
class Student(BaseModel):
    student_id: int
    name: str
    department: str
    year: int
    email: str


# Sample student data
students = [
    Student(
        student_id=101,
        name="Arun",
        department="CSE",
        year=3,
        email="arun@gmail.com"
    ),
    Student(
        student_id=102,
        name="Priya",
        department="IT",
        year=2,
        email="priya@gmail.com"
    ),
    Student(
        student_id=103,
        name="Nishu",
        department="CSE",
        year=3,
        email="nishu@gmail.com"
    )
]


# 1. GET - View all students
@app.get("/Student")
def get_details():
    return students


# 2. GET - View student by ID
@app.get("/Student/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student.student_id == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 3. POST - Add a new student
@app.post("/Student")
def add_student(student: Student):

    for s in students:
        if s.student_id == student.student_id:
            raise HTTPException(
                status_code=400,
                detail="Student ID already exists"
            )

    students.append(student)

    return {
        "message": "Student added successfully",
        "student": student
    }


# 4. PUT - Update student details
@app.put("/Student/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for index, student in enumerate(students):
        if student.student_id == student_id:

            if updated_student.student_id != student_id:
                raise HTTPException(
                    status_code=400,
                    detail="Student ID in body must match URL"
                )

            students[index] = updated_student

            return {
                "message": "Student details updated successfully",
                "student": updated_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 5. DELETE - Delete student details
@app.delete("/Student/{student_id}")
def delete_student(student_id: int):

    for index, student in enumerate(students):
        if student.student_id == student_id:

            deleted_student = students.pop(index)

            return {
                "message": "Student deleted successfully",
                "student": deleted_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
