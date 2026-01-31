from pydantic import BaseModel
from typing import List


class JobBase(BaseModel):
    title: str
    description: str
    required_skills: str


class JobOut(JobBase):
    id: int

    class Config:
        from_attributes = True


class JobMatchResult(BaseModel):
    job: JobOut
    score: float
