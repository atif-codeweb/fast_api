from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
app=FastAPI()

@app.get("/")
def read_root():
    return {"message":"hello atif"}

@app.get('/greet')
def greet():
    return {"message":"greeting"}

@app.get('/greet/')
def greet_name(name:str,age:Optional[int]=None):
    return {"message":f"hello {name} you are {age} years old"}


class Student(BaseModel):
    name:str
    age:int
    roll:int

@app.post('/create_student')
def create_student(student:Student):
    return{
        "name":student.name,
        "age":student.age,
        "roll":student.roll
    }