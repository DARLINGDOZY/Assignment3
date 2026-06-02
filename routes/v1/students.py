from fastapi import APIRouter, Form, File, UploadFile, Depends, HTTPException, status
from schemas.student import StudentCreate
from schemas.assignment import AssignmentCreate
from sqlalchemy.orm import Session
from core.db import get_db
from services.services import StudentServices



student_router = APIRouter()


@student_router.post("/student")
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = StudentServices().create_student(student, db)
    return new_student



@student_router.post("/student/assignment")
def submit_assignment(
    student_name: str = Form(...),
    subject: str = Form(...),
    description: str = Form(...),
    file: UploadFile = File(...)
    ):
    new_assignment = StudentServices.create_assignment(assignment, db)
    