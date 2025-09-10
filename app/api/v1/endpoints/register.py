from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import Optional
from app.core.database import get_db
from app.models.user import User, UserType
from app.schemas.user import UserCreate
from app.services.user_storage import UserStorageService
from app.core.security import get_password_hash

router = APIRouter()

async def create_user_with_profile(
    db: Session,
    email: str,
    username: str,
    full_name: str,
    password: str,
    user_type: UserType,
    profile_picture: Optional[UploadFile] = None,
    phone: Optional[str] = None,
    document: Optional[str] = None
) -> User:
    """Cria um novo usuário com foto de perfil"""
    
    # Criar o usuário
    db_user = User(
        email=email,
        username=username,
        full_name=full_name,
        user_type=user_type.value,
        phone=phone,
        document=document
    )
    db_user.set_password(password)
    
    # Se houver foto de perfil, salvar
    if profile_picture:
        avatar_url = await UserStorageService.save_profile_picture(email, profile_picture)
        db_user.avatar_url = avatar_url
    
    # Salvar no banco de dados
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

@router.post("/register/hospede")
async def register_hospede(
    email: str = Form(...),
    username: str = Form(...),
    full_name: str = Form(...),
    password: str = Form(...),
    phone: Optional[str] = Form(None),
    document: Optional[str] = Form(None),
    profile_picture: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    """Rota para registro de hóspede"""
    try:
        user = await create_user_with_profile(
            db=db,
            email=email,
            username=username,
            full_name=full_name,
            password=password,
            user_type=UserType.HOSPEDE,
            profile_picture=profile_picture,
            phone=phone,
            document=document
        )
        return {"success": True, "user_id": user.id}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/register/guia")
async def register_guia(
    email: str = Form(...),
    username: str = Form(...),
    full_name: str = Form(...),
    password: str = Form(...),
    phone: str = Form(...),
    document: str = Form(...),
    profile_picture: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    """Rota para registro de guia"""
    try:
        user = await create_user_with_profile(
            db=db,
            email=email,
            username=username,
            full_name=full_name,
            password=password,
            user_type=UserType.GUIA,
            profile_picture=profile_picture,
            phone=phone,
            document=document
        )
        return {"success": True, "user_id": user.id}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
