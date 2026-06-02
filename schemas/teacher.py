from pydantic import BaseModel
from uuid import UUID
from typing import Optional

class TeacherBase(BaseModel):
    name: str
    email: str


class TeacherCreate(TeacherBase):
    pass


class Teacher(TeacherBase):
    teacher_id: UUID


    class Config:
        from_attributes = True