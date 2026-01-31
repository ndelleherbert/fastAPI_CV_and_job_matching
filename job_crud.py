from sqlalchemy.orm import Session
from job_database_model import Job


def get_all_jobs(db: Session):
    return db.query(Job).all()


def create_job(db: Session, job: Job):
    job = Job(**job.model_dump())
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


def get_job(db: Session, job_id: int):
    return db.query(Job).filter(Job.id == job_id).first()


def update_job(db: Session, job_id: int, job_update: Job):
    job = db.query(Job).filter(Job.id == job_id).first()
    if job:
        for key, value in job_update.model_dump().items():
            setattr(job, key, value)
        db.commit()
        db.refresh(job)
    return job


def delete_job(db: Session, job_id: int):
    job = db.query(Job).filter(Job.id == job_id).first()
    if job:
        db.delete(job)
        db.commit()
    return job
