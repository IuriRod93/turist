"""
Job Posting API endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from typing import List, Optional
from app.core.database import get_db
from app.models.job_posting import JobPosting, JobApplication, JobType, ExperienceLevel, JobStatus
from app.models.user import User, UserType
from app.schemas.job_posting import (
    JobPostingCreate, JobPostingUpdate, JobPostingResponse,
    JobApplicationCreate, JobApplicationUpdate, JobApplicationResponse,
    JobSearchParams
)
from app.core.security import get_current_user
from datetime import datetime

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/jobs", response_model=List[JobPostingResponse])
async def list_job_postings(
    skip: int = 0,
    limit: int = 20,
    job_type: Optional[JobType] = None,
    location: Optional[str] = None,
    remote_work: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """List all active job postings with filtering options"""
    query = db.query(JobPosting).filter(JobPosting.status == JobStatus.ACTIVE)
    
    if job_type:
        query = query.filter(JobPosting.job_type == job_type.value)
    if location:
        query = query.filter(JobPosting.location.contains(location))
    if remote_work is not None:
        query = query.filter(JobPosting.remote_work == remote_work)
    
    jobs = query.offset(skip).limit(limit).all()
    return jobs

@router.get("/jobs/{job_id}", response_model=JobPostingResponse)
async def get_job_posting(job_id: int, db: Session = Depends(get_db)):
    """Get a specific job posting by ID"""
    job = db.query(JobPosting).filter(JobPosting.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job posting not found")
    
    # Increment view count
    job.views_count += 1
    db.commit()
    
    return job

@router.post("/jobs", response_model=JobPostingResponse)
async def create_job_posting(
    job_data: JobPostingCreate,
    db: Session = Depends(get_db)
):
    """Create a new job posting"""
    # For demo purposes, use first employer or create a default one
    employer = db.query(User).filter(User.user_type == UserType.EMPLOYER.value).first()
    if not employer:
        raise HTTPException(status_code=400, detail="No employer found in system")
    
    job = JobPosting(
        **job_data.dict(),
        employer_id=employer.id
    )
    
    db.add(job)
    db.commit()
    db.refresh(job)
    
    return job

@router.put("/jobs/{job_id}", response_model=JobPostingResponse)
async def update_job_posting(
    job_id: int,
    job_data: JobPostingUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a job posting (owner or admin only)"""
    job = db.query(JobPosting).filter(JobPosting.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job posting not found")
    
    if job.employer_id != current_user.id and current_user.user_type != UserType.ADMIN.value:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only update your own job postings"
        )
    
    update_data = job_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(job, field, value)
    
    job.updated_at = datetime.now()
    db.commit()
    db.refresh(job)
    
    return job

@router.delete("/jobs/{job_id}")
async def delete_job_posting(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a job posting (owner or admin only)"""
    job = db.query(JobPosting).filter(JobPosting.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job posting not found")
    
    if job.employer_id != current_user.id and current_user.user_type != UserType.ADMIN.value:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only delete your own job postings"
        )
    
    db.delete(job)
    db.commit()
    
    return {"message": "Job posting deleted successfully"}

@router.post("/jobs/{job_id}/apply", response_model=JobApplicationResponse)
async def apply_to_job(
    job_id: int,
    application_data: JobApplicationCreate,
    resume_file: Optional[UploadFile] = File(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Apply to a job posting (job seekers only)"""
    if current_user.user_type not in [UserType.JOB_SEEKER.value]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only job seekers can apply to jobs"
        )
    
    # Check if job exists
    job = db.query(JobPosting).filter(JobPosting.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job posting not found")
    
    # Check if user already applied
    existing_application = db.query(JobApplication).filter(
        JobApplication.job_posting_id == job_id,
        JobApplication.applicant_id == current_user.id
    ).first()
    
    if existing_application:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You have already applied to this job"
        )
    
    # Save resume file if provided
    resume_url = None
    if resume_file:
        # Here you would implement file upload logic
        # For now, we'll just store the filename
        resume_url = f"/uploads/resumes/{current_user.id}_{resume_file.filename}"
    
    application = JobApplication(
        job_posting_id=job_id,
        applicant_id=current_user.id,
        cover_letter=application_data.cover_letter,
        additional_info=application_data.additional_info,
        resume_url=resume_url
    )
    
    db.add(application)
    
    # Increment applications count
    job.applications_count += 1
    
    db.commit()
    db.refresh(application)
    
    return application

@router.get("/jobs/{job_id}/applications", response_model=List[JobApplicationResponse])
async def get_job_applications(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all applications for a job posting (employer/admin only)"""
    job = db.query(JobPosting).filter(JobPosting.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job posting not found")
    
    if job.employer_id != current_user.id and current_user.user_type != UserType.ADMIN.value:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only view applications for your own job postings"
        )
    
    applications = db.query(JobApplication).filter(
        JobApplication.job_posting_id == job_id
    ).all()
    
    return applications

@router.get("/my-jobs", response_model=List[JobPostingResponse])
async def get_my_job_postings(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all job postings created by the current employer"""
    if current_user.user_type not in [UserType.EMPLOYER.value, UserType.ADMIN.value]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can view their job postings"
        )
    
    jobs = db.query(JobPosting).filter(JobPosting.employer_id == current_user.id).all()
    return jobs

@router.get("/my-applications", response_model=List[JobApplicationResponse])
async def get_my_applications(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all job applications submitted by the current job seeker"""
    if current_user.user_type not in [UserType.JOB_SEEKER.value]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only job seekers can view their applications"
        )
    
    applications = db.query(JobApplication).filter(
        JobApplication.applicant_id == current_user.id
    ).all()
    
    return applications

@router.post("/search", response_model=List[JobPostingResponse])
async def search_jobs(
    search_params: JobSearchParams,
    db: Session = Depends(get_db)
):
    """Advanced job search with multiple filters"""
    query = db.query(JobPosting).filter(JobPosting.status == JobStatus.ACTIVE)
    
    if search_params.query:
        query = query.filter(
            or_(
                JobPosting.title.contains(search_params.query),
                JobPosting.description.contains(search_params.query),
                JobPosting.company_name.contains(search_params.query)
            )
        )
    
    if search_params.location:
        query = query.filter(JobPosting.location.contains(search_params.location))
    
    if search_params.job_type:
        query = query.filter(JobPosting.job_type == search_params.job_type.value)
    
    if search_params.experience_level:
        query = query.filter(JobPosting.experience_level == search_params.experience_level.value)
    
    if search_params.remote_work is not None:
        query = query.filter(JobPosting.remote_work == search_params.remote_work)
    
    if search_params.salary_min:
        query = query.filter(JobPosting.salary_min >= search_params.salary_min)
    
    # Pagination
    offset = (search_params.page - 1) * search_params.limit
    jobs = query.offset(offset).limit(search_params.limit).all()
    
    return jobs