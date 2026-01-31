from sqlalchemy.orm import Session
from database_model import CV
from schema import CVCreate, CVUpdate, CVOut


def create_cv(db: Session, cv: CVCreate):
    cv = CV(**cv.model_dump())
    db.add(cv)
    db.commit()
    db.refresh(cv)
    return cv


def get_cv(db: Session, cv_id: int):
    return db.query(CV).filter(CV.id == cv_id).first()


def get_cvs(db: Session):
    return db.query(CV).all()


def update_cv(db: Session, cv_id: int, cv_update: CVUpdate):
    cv = db.query(CV).filter(CV.id == cv_id).first()
    if cv:
        for key, value in cv_update.model_dump().items():
            setattr(cv, key, value)
        db.commit()
        db.refresh(cv)
    return cv


def delete_cv(db: Session, cv_id: int):
    cv = db.query(CV).filter(CV.id == cv_id).first()
    if cv:
        db.delete(cv)
        db.commit()
    return cv
