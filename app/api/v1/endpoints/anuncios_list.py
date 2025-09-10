from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.models.anuncio import Anuncio
from app.models.user import User
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("", response_class=HTMLResponse)
async def list_anuncios(
    request: Request,
    tipo: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Lista todos os anúncios com informações completas do usuário"""
    query = db.query(Anuncio).join(User, Anuncio.guia_id == User.id)
    
    if tipo:
        query = query.filter(Anuncio.tipos.contains([tipo]))
    
    anuncios = query.order_by(Anuncio.id.desc()).all()
    
    return templates.TemplateResponse(
        "anuncios/list.html",
        {
            "request": request,
            "anuncios": anuncios
        }
    )

@router.get("/meus", response_class=HTMLResponse)
async def meus_anuncios(
    request: Request,
    db: Session = Depends(get_db)
):
    """Lista apenas os anúncios do usuário logado"""
    if not request.session.get("user"):
        raise HTTPException(status_code=401, detail="Usuário não autenticado")
    
    user_id = request.session["user"]["id"]
    anuncios = db.query(Anuncio).filter(Anuncio.guia_id == user_id).all()
    
    return templates.TemplateResponse(
        "anuncios/list.html",
        {
            "request": request,
            "anuncios": anuncios
        }
    )
