from fastapi import FastAPI

from auth import router as auth_router
from student import router as student_router
from teacher import router as teacher_router
from class_route import router as class_router
from section import router as section_router
from attendance import router as attendance_router
from exam import router as exam_router
from result import router as result_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(student_router)
app.include_router(teacher_router)
app.include_router(class_router)
app.include_router(section_router)
app.include_router(attendance_router)
app.include_router(exam_router)
app.include_router(result_router)
