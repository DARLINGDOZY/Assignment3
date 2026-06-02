from sqlalchemy import String, Column, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from core.db import Base

class Student(Base):
    __tablename__ = "students"

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name:Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    email:Mapped[str] = mapped_column(String(100), unique=True, nullable=False)


class Teacher(Base):
    __tablename__ = "teachers"

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name:Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    email:Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    comments = relationship("Comment", back_populates="teacher")

class Assignment(Base):
    __tablename__ = "assignments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    subject: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str] = mapped_column(String(300), nullable=False)

    comments = relationship("Comment", back_populates="assignment")

class Comment(Base):
    __tablename__ = "comments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    comment: Mapped[str] = mapped_column(String(500), nullable=False)
    teacher_id: Mapped[int] = mapped_column(ForeignKey("teachers.id"), nullable=False)
    assignment_id: Mapped[int] = mapped_column(ForeignKey("assignments.id"), nullable=False)

    teacher = relationship("Teacher", back_populates="comments")
    assignment = relationship("Assignment", back_populates="comments")
