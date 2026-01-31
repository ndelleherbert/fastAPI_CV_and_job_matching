import re


def tokenize(text: str):
    return set(re.findall(r"\b\w+\b", text.lower()))


def match_cv_to_job(cv, job):
    cv_skills = tokenize(cv.skills)
    job_skills = tokenize(job.required_skills)
    if not job_skills:
        return 0.0
    skill_match = len(cv_skills & job_skills) / len(job_skills)
    cv_exp = tokenize(cv.experience or "")
    job_desc = tokenize(job.description)
    exp_match = len(cv_exp & job_desc) / max(len(job_desc), 1)
    score = round((skill_match * 0.7 + exp_match * 0.3) * 100, 2)
    return score
