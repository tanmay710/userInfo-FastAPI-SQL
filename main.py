from fastapi import FastAPI,HTTPException,Depends,status,Request
from fastapi.responses import JSONResponse
from routes import degree_routes,user_routes,education_routes,personalInfo_routes,honors_routes,degree_honors_routes,course_routes,professor_routes,grades_routes,courseList_routes,completed_course_routes
from database.database import engine,Base
import  auth.auth as auth
from custom_exceptions.unique_constraint_exception import UniqueConstraintViolation
from models.courseList_model import CourseList
from models.grades_model import Grades
from models.professor_model import Professor
from models.completed_course_model import CompletedCourse
app = FastAPI()

Base.metadata.create_all(bind= engine)

app.include_router(user_routes.router)
app.include_router(user_routes.user_router)
app.include_router(personalInfo_routes.router)
app.include_router(education_routes.router)
app.include_router(degree_routes.router)
app.include_router(honors_routes.router)
app.include_router(degree_honors_routes.router)
app.include_router(course_routes.router)
app.include_router(professor_routes.router)
app.include_router(grades_routes.router)
app.include_router(courseList_routes.router)
app.include_router(completed_course_routes.router)

@app.exception_handler(UniqueConstraintViolation)
async def unique_constraint_violation_handler(request : Request,exc : UniqueConstraintViolation):
    return JSONResponse(
        status_code= exc.status_code,
        content = {"message":"unique constraint violated","details": exc.detail}
    )