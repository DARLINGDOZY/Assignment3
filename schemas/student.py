from pydantic import BaseModel
from uuid import UUID


class StudentBase(BaseModel):
    name: str
    email: str


class StudentCreate(StudentBase):
    pass


class Student(StudentBase):
    student_id: UUID


    class Config:
        from_attributes = True