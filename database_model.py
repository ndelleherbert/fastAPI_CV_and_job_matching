from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text
from database import Base


class CV(Base):
    __tablename__ = "cvs"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    skills = Column(Text)
    experience = Column(Text)
    education = Column(Text)
