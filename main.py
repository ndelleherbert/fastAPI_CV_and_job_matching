from fastapi import FastAPI
from database import engine
from database import Base
from job_router import job_router
from router import router
from database_model import CV
from job_database_model import Job

app = FastAPI()

app.include_router(router)
app.include_router(job_router)
# Create tables
Base.metadata.create_all(bind=engine)


@app.get("/")
async def greeting():
    return {"message": "Welcome to my Application"}
