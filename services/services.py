from sqlalchemy.orm import Session
from sqlalchemy import select
from models.all_models import Student, Assignment, Teacher, Comment
from schemas.student import StudentCreate
from schemas.teacher import TeacherCreate
from schemas.comment import CommentCreate
from schemas.assignment import AssignmentCreate



# Student Services
class StudentServices:
    def create_student(self, student: StudentCreate, db: Session):
        new_student = Student (
            name=student.name,
            email=student.email
        )
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return new_student


    def create_assignment(self, assignment: AssignmentCreate, db: Session):
        new_assignment = Assignment (
            subject=assignment.subject,
            description=assignment.description
        )
        db.add(new_assignment)
        db.commit()
        db.refresh(new_assignment)
        return new_assignment


# Teacher Services
class TeacherServices:
    def create_teacher(self, teacher: TeacherCreate, db: Session):
        new_teacher = Teacher (
            name=teacher.name,
            email=teacher.email
        )
        db.add(new_teacher)
        db.commit()
        db.refresh(new_teacher)
        return new_teacher


    def get_all_assignments():
        pass


    def comment_on_assignment(self, comment: CommentCreate, db: Session):
        new_comment = Comment(
            comment=comment.message,
            teacher_id=comment.teacher_id,
            assignment_id=comment.assignment_id
        )
        db.add(new_comment)
        db.commit()
        db.refresh(new_comment)
        return new_comment