from pydantic import BaseModel

from pydantic import BaseModel

from pydantic import BaseModel
from typing import Optional


class CVBase(BaseModel):
    full_name: str
    email: str
    skills: str
    experience: Optional[str] = None
    education: Optional[str] = None


class CVCreate(CVBase):
    pass


class CVUpdate(BaseModel):
    full_name: str
    skills: str
    experience: str
    education: str


class CVOut(CVBase):
    id: int

    class Config:
        orm_mode = True


