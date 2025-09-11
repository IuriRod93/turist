"""
Job Posting models for the job platform
"""

from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, JSON, Text, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
from app.services.user_storage import UserStorageService
from typing import List
import json
import enum

class JobType(enum.Enum):
    FULL_TIME = "full_time"
    PART_TIME = "part_time"
    CONTRACT = "contract"
    FREELANCE = "freelance"
    INTERNSHIP = "internship"
    TEMPORARY = "temporary"

class ExperienceLevel(enum.Enum):
    ENTRY = "entry"
    JUNIOR = "junior"
    MID = "mid"
    SENIOR = "senior"
    EXECUTIVE = "executive"

class JobStatus(enum.Enum):
    ACTIVE = "active"
    PAUSED = "paused"
    CLOSED = "closed"
    DRAFT = "draft"

class JobPosting(Base):
    __tablename__ = "job_postings"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)  # Job title
    company_name = Column(String(255), nullable=False)  # Company name
    description = Column(Text, nullable=False)  # Job description
    requirements = Column(Text, nullable=True)  # Job requirements
    responsibilities = Column(Text, nullable=True)  # Job responsibilities
    
    # Job details
    job_type = Column(String(20), nullable=False, default=JobType.FULL_TIME.value)
    experience_level = Column(String(20), nullable=False, default=ExperienceLevel.ENTRY.value)
    location = Column(String(255), nullable=False)  # Job location
    remote_work = Column(Boolean, default=False)  # Remote work option
    
    # Compensation
    salary_min = Column(Float, nullable=True)  # Minimum salary
    salary_max = Column(Float, nullable=True)  # Maximum salary
    salary_currency = Column(String(10), default="BRL")
    benefits = Column(JSON, default=list)  # List of benefits
    
    # Application details
    application_deadline = Column(Date, nullable=True)
    contact_email = Column(String(255), nullable=True)
    application_url = Column(String(500), nullable=True)
    
    # Status and metadata
    status = Column(String(20), default=JobStatus.ACTIVE.value)
    images = Column(JSON, default=list)  # Company/job images
    tags = Column(JSON, default=list)  # Skills/tags
    views_count = Column(Integer, default=0)
    applications_count = Column(Integer, default=0)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Foreign keys
    employer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Relationships
    employer = relationship("User", back_populates="job_postings")
    applications = relationship("JobApplication", back_populates="job_posting")
    
    async def add_image(self, file, user_email: str) -> str:
        """Adds a new image to the job posting"""
        image_path = await UserStorageService.save_anuncio_image(user_email, file, self.id)
        if isinstance(self.images, str):
            current_images = json.loads(self.images)
        else:
            current_images = self.images or []
        current_images.append(image_path)
        self.images = current_images
        return image_path

    def get_image_urls(self) -> List[str]:
        """Returns the list of image URLs for the job posting"""
        if isinstance(self.images, str):
            return json.loads(self.images)
        return self.images or []

    def get_primary_image(self) -> str:
        """Returns the URL of the first image or a default image"""
        images = self.get_image_urls()
        return images[0] if images else "/static/images/default_job.png"
    
    def get_salary_range(self) -> str:
        """Returns formatted salary range"""
        if self.salary_min and self.salary_max:
            return f"{self.salary_currency} {self.salary_min:,.0f} - {self.salary_max:,.0f}"
        elif self.salary_min:
            return f"{self.salary_currency} {self.salary_min:,.0f}+"
        elif self.salary_max:
            return f"Up to {self.salary_currency} {self.salary_max:,.0f}"
        return "Salary not specified"

class JobApplication(Base):
    __tablename__ = "job_applications"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Application details
    cover_letter = Column(Text, nullable=True)
    resume_url = Column(String(500), nullable=True)  # Path to uploaded resume
    additional_info = Column(Text, nullable=True)
    
    # Status
    status = Column(String(20), default="pending")  # pending, reviewed, accepted, rejected
    notes = Column(Text, nullable=True)  # Employer notes
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Foreign keys
    job_posting_id = Column(Integer, ForeignKey("job_postings.id"), nullable=False)
    applicant_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Relationships
    job_posting = relationship("JobPosting", back_populates="applications")
    applicant = relationship("User", back_populates="job_applications")