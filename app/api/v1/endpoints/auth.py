
from fastapi import APIRouter, Depends, HTTPException, status, Request, Form
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserLogin, Token
from app.core import security
from app.models.user import UserType
from fastapi.responses import RedirectResponse

router = APIRouter()

# Superusuário fixo
SUPERUSER_USERNAME = "Admin"
SUPERUSER_PASSWORD = "admin123"
SUPERUSER_TYPE = UserType.ADMIN

from fastapi.responses import RedirectResponse

@router.post("/login")
def login_user(
    request: Request,
    username_or_email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    # Força o redirecionamento para o dashboard do hóspede após login
    dashboard_url = "/hospede/dashboard"

    # Superusuário fixo
    import time
    if (
        username_or_email.lower() == SUPERUSER_USERNAME.lower()
        and password == SUPERUSER_PASSWORD
    ):
        response = RedirectResponse(url=dashboard_url, status_code=302)
        response.set_cookie(key="user_id", value="1", httponly=True)
        response.set_cookie(key="login_time", value=str(int(time.time())), httponly=True)
        return response

    # Buscar usuário por username ou email
    user = db.query(User).filter(
        (User.username == username_or_email)
        | (User.email == username_or_email)
    ).first()
    if not user or not security.verify_password(password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário ou senha incorretos",
        )
    user_type = user.user_type.value if hasattr(user.user_type, 'value') else str(user.user_type)
    dashboard_map = {
        "hospede": "/hospede/dashboard",
        "empresa": "/hospede/dashboard",
        "admin": "/hospede/dashboard",
        "cliente": "/cliente/dashboard"
    }
    dashboard_url = dashboard_map.get(user_type, "/")
    response = RedirectResponse(url=dashboard_url, status_code=302)
    response.set_cookie(key="user_id", value=str(user.id), httponly=True)
    response.set_cookie(key="login_time", value=str(int(time.time())), httponly=True)
    return response
