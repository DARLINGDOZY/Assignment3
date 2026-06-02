from pydantic import BaseModel
from uuid import UUID

class AssignmentBase(BaseModel):
    student_name: str
    subject: str
    description: str


class AssignmentCreate(AssignmentBase):
    pass



class Assignment(AssignmentBase):
    assignment_id: UUID


    class Config:
        from_attributes = True

