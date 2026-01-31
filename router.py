from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
import schema
from database import SessionLocal

router = APIRouter(prefix="/cvs", tags=["CVs"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ CREATE CV
@router.post("/", response_model=schema.CVOut)
def create_cv(cv: schema.CVCreate, db: Session = Depends(get_db)):
    return crud.create_cv(db, cv)


# ✅ READ CV
@router.get("/{cv_id}", response_model=schema.CVOut)
def read_cv(cv_id: int, db: Session = Depends(get_db)):
    cv = crud.get_cv(db, cv_id)
    if not cv:
        raise HTTPException(status_code=404, detail="CV not found")
    return cv


@router.get("/", response_model=list[schema.CVOut])
def read_cvs(db: Session = Depends(get_db)):
    return crud.get_cvs(db)


# ✅ UPDATE CV
@router.put("/{cv_id}", response_model=schema.CVOut)
def update_cv(cv_id: int, cv: schema.CVUpdate, db: Session = Depends(get_db)):
    updated = crud.update_cv(db, cv_id, cv)
    if not updated:
        raise HTTPException(status_code=404, detail="CV not found")
    return updated


# ✅ DELETE CV
@router.delete("/{cv_id}")
def delete_cv(cv_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_cv(db, cv_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="CV not found")
    return {"message": "CV deleted successfully"}
