
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    student_id: int
    name: str
    department: str
    year: int
    email: str


# Student data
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


@app.get("/Student")
def get_details():
    return students
