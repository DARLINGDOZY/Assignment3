from pydantic import BaseModel
from uuid import UUID


class CommentBase(BaseModel):
    message: str
    teacher_id: int
    assignment_id: int


class CommentCreate(CommentBase):
    pass


class Comment(CommentBase):
    comment_id: UUID


    class Config:
        from_attributes = True