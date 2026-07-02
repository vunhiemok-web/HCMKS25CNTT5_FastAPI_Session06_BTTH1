from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class Course(BaseModel):
    id : int
    code : str
    name : str
    duration : int
    fee : int
    
class createCourse(BaseModel):
    code : str
    name : str
    duration : int
    fee : int

@app.post("/courses")
def add_course(course : createCourse):
    new_course = Course(
        id = len(courses) + 1,
        **course.model_dump()
    ).model_dump()
    courses.append(new_course)
    return{
        "status_code":"200",
        "message": "Thêm thành công",
        "data": new_course
    }
@app.get("/courses")
def show_course(keyword : Optional[str] = None, min_fee: int = 2000000, max_fee: int = 4000000):
    course_filter = []
    for index, course in enumerate(courses):
        if keyword is not None and keyword.lower() not in course["name"].lower():
            continue
        else:
            if min_fee <= course["fee"] <= max_fee:
                course_filter.append(courses[index])
            else:
                continue
    return course_filter

@app.get("/courses/{course_id}")
def infor_course(course_id : int):
    found_course = []
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            return course
    raise HTTPException(status_code=404, detail="Course not found")

@app.put("/courses/{course_id}")
def update_student(course_id : int, course : createCourse):
    for index, std in enumerate(courses):
        if std["id"] == course_id:
            courses[index].update(course.model_dump())
            return {
                "status_code": "200",
                "message":"Cập nhật thành công",
                "data": courses
            }
    return {"message": "Student not found."}

@app.delete("/courses/{course_id}")
def delete_student(course_id : int):
    for index, std in enumerate(courses):
        if std["id"] == course_id:
            courses.pop(index)
            return {
                "status_code": "200",
                "message":"Xóa thành công",
                "data": courses
            }
    return {"message": "Student not found."}
