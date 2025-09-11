from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.models.job_posting import JobPosting
from app.models.user import User
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("", response_class=HTMLResponse)
async def meu_free_demo(
    request: Request,
    db: Session = Depends(get_db)
):
    """MeuFree Job Platform Demo Page"""
    # Get job postings data (optional - for future dynamic content)
    jobs = db.query(JobPosting).limit(6).all()
    
    return templates.TemplateResponse(
        "meu_free_demo.html",
        {
            "request": request,
            "jobs": jobs,
            "title": "MeuFree - Plataforma de Empregos"
        }
    )