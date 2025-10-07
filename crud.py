from fastapi import FastAPI,  HTTPException
from pydantic import BaseModel
from typing import List


app=FastAPI()

#define the model
class Student(BaseModel):
    id:int
    name:str
    age:int

class StudentUpdate(BaseModel):
    name:str
    age:int

students=[]

#post endpoint to add a new student 
@app.post("/student", response_model=Student)
async def add_student(student:Student):
    students.append(student)
    return student

#Get all students
@app.get("/students", response_model=List[Student])
async def get_students():
    return students

#get one students by id
@app.get("/student/{student_id}", response_model=Student)
async def get_student(student_id:int):
    for student in students:
        if student.id==student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

#update a student by id
@app.put("/student/{student_id}", response_model=Student)
async def update_student(student_id:int, updated_student:StudentUpdate):
    for index, student in enumerate(students):
        if student.id==student_id:
            students[index].name = updated_student.name
            students[index].age = updated_student.age
            return students[index]
    raise HTTPException(status_code=404, detail="Student not found")

#delete a student by id 
@app.delete("/student/{student_id}")
async def delete_student(student_id:int):
    for index, student in enumerate(students):
        if student.id==student_id:
            del students[index]
            return {"detail: Student deleted"}
    raise HTTPException(status_code=404, detail="Student not found")

    