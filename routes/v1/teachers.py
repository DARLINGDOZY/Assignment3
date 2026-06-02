from fastapi import APIRouter, Depends, HTTPException, status
from schemas.teacher import TeacherCreate
from schemas.comment import CommentCreate
from sqlalchemy.orm import Session
from core.db import get_db
from services.services import TeacherServices


teacher_router = APIRouter()


@teacher_router.post("/teacher/")
def create_teacher(teacher: TeacherCreate, db: Session = Depends(get_db)):
    new_teacher = TeacherServices().create_teacher(teacher, db)
    return new_teacher


@teacher_router.post("/teacher/assignment/comment")
def comment_on_assignment(comment: CommentCreate, db: Session = Depends(get_db)):
    new_comment = TeacherServices().comment_on_assignment(comment, db)
    return new_comment


@teacher_router.get("/teacher/assignment")
def get_all_assignments():
    pass


@teacher_router.get("/assignment/{id}")
def get_assignment_by_id ():
    pass