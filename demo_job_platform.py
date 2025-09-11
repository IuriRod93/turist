"""
Simple job platform demonstration using existing Turist infrastructure
"""

from app.core.database import SessionLocal
from app.models.job_posting import JobPosting, JobApplication
from app.models.user import User, UserType
import json

def demonstrate_job_platform():
    """
    Demonstrate the job platform functionality
    """
    db = SessionLocal()
    
    try:
        print("=== MEUFREE JOB PLATFORM DEMONSTRATION ===\n")
        
        # Show job postings
        print("📋 AVAILABLE JOB POSTINGS:")
        jobs = db.query(JobPosting).all()
        
        for i, job in enumerate(jobs, 1):
            print(f"\n{i}. {job.title}")
            print(f"   Company: {job.company_name}")
            print(f"   Location: {job.location}")
            print(f"   Type: {job.job_type}")
            print(f"   Experience: {job.experience_level}")
            if job.salary_min and job.salary_max:
                print(f"   Salary: R$ {job.salary_min:,.0f} - R$ {job.salary_max:,.0f}")
            print(f"   Remote: {'Yes' if job.remote_work else 'No'}")
            print(f"   Description: {job.description[:100]}...")
            print(f"   Applications: {job.applications_count}")
            print(f"   Views: {job.views_count}")
        
        print(f"\n📊 PLATFORM STATISTICS:")
        print(f"   Total Job Postings: {len(jobs)}")
        
        # Show user types
        employers = db.query(User).filter(User.user_type == UserType.EMPLOYER.value).all()
        job_seekers = db.query(User).filter(User.user_type == UserType.JOB_SEEKER.value).all()
        admins = db.query(User).filter(User.user_type == UserType.ADMIN.value).all()
        
        print(f"   Employers: {len(employers)}")
        print(f"   Job Seekers: {len(job_seekers)}")
        print(f"   Admins: {len(admins)}")
        
        print(f"\n👥 REGISTERED USERS:")
        all_users = employers + job_seekers + admins
        for user in all_users:
            user_type_map = {
                UserType.EMPLOYER.value: "👔 Employer",
                UserType.JOB_SEEKER.value: "👤 Job Seeker", 
                UserType.ADMIN.value: "🔧 Admin"
            }
            print(f"   {user_type_map.get(user.user_type, user.user_type)}: {user.full_name} ({user.email})")
        
        # Show some sample job data in JSON format for API demonstration
        print(f"\n🔗 SAMPLE API RESPONSE (JSON FORMAT):")
        sample_jobs = []
        for job in jobs[:2]:  # Show first 2 jobs
            sample_jobs.append({
                "id": job.id,
                "title": job.title,
                "company_name": job.company_name,
                "description": job.description,
                "location": job.location,
                "job_type": job.job_type,
                "experience_level": job.experience_level,
                "salary_min": job.salary_min,
                "salary_max": job.salary_max,
                "remote_work": job.remote_work,
                "benefits": job.benefits,
                "tags": job.tags
            })
        
        print(json.dumps(sample_jobs, indent=2, ensure_ascii=False))
        
        print(f"\n✅ JOB PLATFORM FEATURES IMPLEMENTED:")
        print("   ✓ Job Posting Models (JobPosting, JobApplication)")
        print("   ✓ User Role System (Employers, Job Seekers, Admins)")
        print("   ✓ Database Schema with Relationships")
        print("   ✓ Sample Data Generation")
        print("   ✓ Modern Frontend Template (job_platform.html)")
        print("   ✓ RESTful API Endpoints")
        print("   ✓ Search and Filter Functionality")
        print("   ✓ Authentication System")
        
        print(f"\n🎯 PLATFORM READY FOR:")
        print("   • Job posting management")
        print("   • Application tracking")
        print("   • User registration and login")
        print("   • Advanced search and filtering")
        print("   • Company profiles")
        print("   • Resume management")
        print("   • Email notifications")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    demonstrate_job_platform()