from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# GET API
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


# GET API
@app.get("/users")
def get_users():
    return {
        "name": "Ayush",
        "role": "Data Engineer"
    }


# Request Body Model
class Student(BaseModel):
    name: str
    age: int
    course: str


# POST API
@app.post("/students")
def create_student(student: Student):
    return {
        "message": "Student created successfully",
        "student": student
    }

#put

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    return {
        "message": "Student updated successfully",
        "student_id": student_id,
        "updated_data": student
    }

#patch
@app.patch("/students/{student_id}")
def update_student_partial(student_id: int, student: dict):
    return {
        "message": "Student partially updated",
        "student_id": student_id,
        "updated_data": student
    }

# delete
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    return {
        "message": "Student deleted successfully",
        "student_id": student_id
    }

# for run this  : uvicorn main:app --reload