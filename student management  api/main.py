from fastapi import FastAPI

app = FastAPI()

students = {}

@app.get("/")
def home():
    return {"message": "Student Management API"}

@app.get("/students")
def get_students():
    return students

@app.post("/students")
def add_student(student: dict):
    students.append(student)
    return {"message": "Student Added Successfully"}

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: dict):

    for student in students:
        if student["id"] == student_id:
            student.update(updated_student)
            return {"message": "Student Updated"}

    return {"message": "Student Not Found"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return {"message": "Student Deleted"}

    return {"message": "Student Not Found"}