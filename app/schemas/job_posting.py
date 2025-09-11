"""
Job Posting schemas for the job platform
"""

from pydantic import BaseModel, validator
from typing import List, Optional
from datetime import date, datetime
from app.models.job_posting import JobType, ExperienceLevel, JobStatus

class JobPostingBase(BaseModel):
    title: str
    company_name: str
    description: str
    requirements: Optional[str] = None
    responsibilities: Optional[str] = None
    job_type: JobType
    experience_level: ExperienceLevel
    location: str
    remote_work: bool = False
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None
    salary_currency: str = "BRL"
    benefits: List[str] = []
    application_deadline: Optional[date] = None
    contact_email: Optional[str] = None
    application_url: Optional[str] = None
    tags: List[str] = []

class JobPostingCreate(JobPostingBase):
    pass

class JobPostingUpdate(BaseModel):
    title: Optional[str] = None
    company_name: Optional[str] = None
    description: Optional[str] = None
    requirements: Optional[str] = None
    responsibilities: Optional[str] = None
    job_type: Optional[JobType] = None
    experience_level: Optional[ExperienceLevel] = None
    location: Optional[str] = None
    remote_work: Optional[bool] = None
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None
    salary_currency: Optional[str] = None
    benefits: Optional[List[str]] = None
    application_deadline: Optional[date] = None
    contact_email: Optional[str] = None
    application_url: Optional[str] = None
    status: Optional[JobStatus] = None
    tags: Optional[List[str]] = None

class JobPostingResponse(JobPostingBase):
    id: int
    status: JobStatus
    images: List[str] = []
    views_count: int = 0
    applications_count: int = 0
    created_at: datetime
    updated_at: Optional[datetime] = None
    employer_id: int
    
    class Config:
        from_attributes = True

class JobApplicationBase(BaseModel):
    cover_letter: Optional[str] = None
    additional_info: Optional[str] = None

class JobApplicationCreate(JobApplicationBase):
    job_posting_id: int

class JobApplicationUpdate(BaseModel):
    cover_letter: Optional[str] = None
    additional_info: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class JobApplicationResponse(JobApplicationBase):
    id: int
    status: str
    resume_url: Optional[str] = None
    notes: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    job_posting_id: int
    applicant_id: int
    
    class Config:
        from_attributes = True

class JobSearchParams(BaseModel):
    query: Optional[str] = None
    location: Optional[str] = None
    job_type: Optional[JobType] = None
    experience_level: Optional[ExperienceLevel] = None
    remote_work: Optional[bool] = None
    salary_min: Optional[float] = None
    tags: Optional[List[str]] = None
    page: int = 1
    limit: int = 20