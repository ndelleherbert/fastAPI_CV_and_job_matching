from fastapi import Depends, HTTPException, APIRouter
from sqlalchemy.orm import Session

from database import SessionLocal
from matcher import match_cv_to_job
from database_model import CV
from job_crud import (
    get_all_jobs,
    create_job,
    get_job,
    update_job as update_job_crud
)
from job_schema import JobMatchResult, JobOut, JobBase

job_router = APIRouter(prefix="/Available Jobs", tags=["Available Jobs"])


# -------------------------
# Database Dependency
# -------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------------------------
# Match CV to Jobs
# -------------------------
@job_router.get("/cvs/{cv_id}/match", response_model=list[JobMatchResult])
def match_jobs(cv_id: int, db: Session = Depends(get_db)):
    cv = db.query(CV).filter(CV.id == cv_id).first()
    if not cv:
        raise HTTPException(status_code=404, detail="CV not found")

    jobs = get_all_jobs(db)
    results = []

    for job in jobs:
        score = match_cv_to_job(cv, job)
        if score > 0:
            results.append(
                JobMatchResult(
                    job=job,
                    score=score
                )
            )

    results.sort(key=lambda x: x.score, reverse=True)
    return results


# -------------------------
# Create Job
# -------------------------
@job_router.post("/", response_model=JobOut)
def create_new_job(job: JobOut, db: Session = Depends(get_db)):
    return create_job(db, job)


# -------------------------
# Read Single Job
# -------------------------
@job_router.get("/{job_id}", response_model=JobOut)
def read_job(job_id: int, db: Session = Depends(get_db)):
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


# -------------------------
# Read All Jobs
# -------------------------
@job_router.get("/", response_model=list[JobOut])
def read_all_jobs(db: Session = Depends(get_db)):
    return get_all_jobs(db)


# -------------------------
# Update Job
# -------------------------
@job_router.put("/{job_id}", response_model=JobBase)
def update_job_endpoint(
    job_id: int,
    job_update: JobBase,
    db: Session = Depends(get_db)
):
    return update_job_crud(db, job_id, job_update)


# -------------------------
# Delete Job
# -------------------------
@job_router.delete("/{job_id}", response_model=dict)
def delete_job(job_id: int, db: Session = Depends(get_db)):
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    db.delete(job)
    db.commit()
    return {"message": "Job deleted successfully"}
