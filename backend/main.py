
from fastapi import FastAPI
from schema import Student
from fastapi.responses import FileResponse
import json

app = FastAPI()

@app.get("/")
def home():
    return FileResponse("../frontend/index.html")

@app.get('/get_student')
def index():
    db = json.load(open('student_data.json','r',encoding='utf-8-sig'))
    return db

@app.get('/get_student/{roll}')
def get_student_record(roll:int):
    db = json.load(open('student_data.json','r',encoding='utf-8-sig'))

    if str(roll) not in db:
        return {"Message": "Student not found"}

    return db[str(roll)]

@app.post('/add_student')
def add_student(obj:Student):
    roll = obj.roll
    name = obj.name
    marks = obj.marks
    address = obj.address
    placed = obj.placed

    db = json.load(open('student_data.json','r',encoding='utf-8-sig'))

    if str(roll) in db:
        return {"Message": "Student already exists"}

    db[str(roll)] = {'Name':name,'Marks':marks,'Address':address,'Placed':placed}

    json.dump(db, open('student_data.json','w'),indent=4)

    return {'Student added successfully':db[str(roll)]}

@app.delete('/delete_student/{roll}')
def delete_student(roll:int):
    db = json.load(open('student_data.json','r',encoding='utf-8-sig'))

    if str(roll) not in db:
        return {"Message": "Student not found"}

    record = db.pop(str(roll))

    json.dump(db, open('student_data.json','w'),indent=4)

    return {'Deleted Record':record}

@app.put('/edit_student/{roll}')
def edit_student(roll:int,obj:Student):
    name = obj.name
    marks = obj.marks
    address = obj.address
    placed = obj.placed

    db = json.load(open('student_data.json','r',encoding='utf-8-sig'))

    if str(roll) not in db:
        return {"Message": "Student not found"}

    db[str(roll)] = {'Name':name,'Marks':marks,'Address':address,'Placed':placed}

    json.dump(db, open('student_data.json','w'),indent=4)

    return {'Student updated successfully':db[str(roll)]}
