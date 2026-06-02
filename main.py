from fastapi import FastAPI
from core.db import Base, engine
from routes.v1.students import student_router
from routes.v1.teachers import teacher_router


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(student_router, prefix="", tags=["Student"])
app.include_router(teacher_router, prefix="", tags=["Teacher"])