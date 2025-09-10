
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.models.user import User
from app.core.database import get_db

templates = Jinja2Templates(directory="templates")
router = APIRouter()

# Página de anúncios de hospedagens (quartos)
@router.get("/anuncios", response_class=HTMLResponse)
def anuncios_hospedagem_html(request: Request):
    user = getattr(request, 'user', None)
    if not user:
        user = getattr(request.state, 'user', None)
    return templates.TemplateResponse("anuncios.html", {"request": request, "current_user": user or None})

@router.get("/anuncios/frotistas", response_class=HTMLResponse)
def anuncios_frotistas_html(request: Request):
    return templates.TemplateResponse("frotista/anuncio.html", {"request": request})

@router.get("/anuncios/guia", response_class=HTMLResponse)
async def anuncios_guia_html(request: Request, db: Session = Depends(get_db)):
    import time
    user_id = request.cookies.get("user_id")
    login_time = request.cookies.get("login_time")
    now = int(time.time())
    if not login_time or (now - int(login_time)) > 300:
        from fastapi.responses import RedirectResponse
        return RedirectResponse(url="/hospede/login", status_code=302)
    user = None
    if user_id:
        user = db.query(User).filter(User.id == int(user_id)).first()
    return templates.TemplateResponse("guia/anuncios.html", {"request": request, "user": user})

# Adicione outras rotas HTML amigáveis conforme necessário
