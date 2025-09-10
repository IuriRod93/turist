
from fastapi import APIRouter, Body, Depends, Request, Form, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse, RedirectResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.models.reserva import Reserva
from app.models.notificacao import Notificacao
from app.services.inter_api import listar_pagamentos_inter
from app.utils.plano_utils import registrar_log
from app.models.log import Log
from app.schemas.log import LogResponse
from typing import List
import os
import json
import csv
from io import StringIO
from datetime import datetime
from sqlalchemy import func, extract

router = APIRouter()
templates = Jinja2Templates(directory="templates")

# Usuários mais requisitados (mais reservas)
@router.get("/api/v1/admin/usuarios-mais-requisitados")
def usuarios_mais_requisitados(db: Session = Depends(get_db)):
    from app.models.reserva import Reserva
    from app.models.user import User
    results = (
        db.query(User.id, User.full_name, func.count(Reserva.id).label("total_reservas"))
        .join(Reserva, Reserva.cliente_id == User.id)
        .group_by(User.id)
        .order_by(func.count(Reserva.id).desc())
        .limit(10)
        .all()
    )
    return [{"id": r.id, "nome": r.full_name, "total_reservas": r.total_reservas} for r in results]

# Visitas por semana (clientes)
@router.get("/api/v1/admin/visitas-semana")
def visitas_por_semana(db: Session = Depends(get_db)):
    from app.models.log import Log
    # Supondo que Log armazene acessos dos clientes (acao='login' ou similar)
    visitas = (
        db.query(
            extract('year', Log.data).label('ano'),
            extract('week', Log.data).label('semana'),
            func.count(Log.id).label('total')
        )
        .filter(Log.acao == 'login')
        .group_by('ano', 'semana')
        .order_by('ano', 'semana')
        .all()
    )
    return [
        {"ano": int(v.ano), "semana": int(v.semana), "total": v.total}
        for v in visitas
    ]

from fastapi import APIRouter, Body, Depends, Request, Form, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse, RedirectResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.models.reserva import Reserva
from app.models.notificacao import Notificacao
from app.services.inter_api import listar_pagamentos_inter
from app.utils.plano_utils import registrar_log
from app.models.log import Log
from app.schemas.log import LogResponse
from typing import List
import os
import json
import csv
from io import StringIO
from datetime import datetime

router = APIRouter()
templates = Jinja2Templates(directory="templates")

# Endpoint detalhado de logs com filtros e exportação
@router.get("/api/v1/admin/logs", response_model=List[LogResponse])
def listar_logs(
    request: Request,
    db: Session = Depends(get_db),
    usuario_id: int = None,
    acao: str = None,
    data_ini: str = None,
    data_fim: str = None,
    export: bool = False
):
    admin_auth = request.cookies.get("admin_auth")
    if admin_auth != "ok":
        return JSONResponse(status_code=401, content={"error": "Não autorizado"})
    query = db.query(Log)
    if usuario_id:
        query = query.filter(Log.usuario_id == usuario_id)
    if acao:
        query = query.filter(Log.acao.ilike(f"%{acao}%"))
    if data_ini:
        try:
            dt_ini = datetime.fromisoformat(data_ini)
            query = query.filter(Log.data >= dt_ini)
        except Exception:
            pass
    if data_fim:
        try:
            dt_fim = datetime.fromisoformat(data_fim)
            query = query.filter(Log.data <= dt_fim)
        except Exception:
            pass
    logs = query.order_by(Log.data.desc()).all()
    # Enriquecer com nome do usuário
    result = []
    for log in logs:
        usuario_nome = log.usuario.full_name if hasattr(log, 'usuario') and log.usuario else None
        result.append(LogResponse(
            id=log.id,
            acao=log.acao,
            detalhes=log.detalhes,
            data=log.data,
            usuario_id=log.usuario_id,
            usuario_nome=usuario_nome,
            ip=log.ip
        ))
    if export:
        # Exportar CSV
        si = StringIO()
        writer = csv.writer(si)
        writer.writerow(["ID", "Data", "Usuário", "Ação", "Detalhes", "IP"])
        for l in result:
            writer.writerow([
                l.id,
                l.data.strftime("%Y-%m-%d %H:%M:%S"),
                l.usuario_nome or l.usuario_id or '-',
                l.acao,
                l.detalhes or '',
                l.ip or ''
            ])
        si.seek(0)
        return StreamingResponse(si, media_type="text/csv", headers={"Content-Disposition": "attachment; filename=logs.csv"})
    return result
# Bloquear usuário
@router.post("/api/v1/admin/usuarios/{user_id}/bloquear")
def bloquear_usuario(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return JSONResponse(status_code=404, content={"error": "Usuário não encontrado"})
    user.is_active = False
    db.commit()
    registrar_log(db, acao="Bloquear Usuário", detalhes=f"Usuário {user.username} bloqueado pelo admin.", usuario_id=user_id)
    return {"ok": True}

# Desbloquear usuário
@router.post("/api/v1/admin/usuarios/{user_id}/desbloquear")
def desbloquear_usuario(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return JSONResponse(status_code=404, content={"error": "Usuário não encontrado"})
    user.is_active = True
    db.commit()
    registrar_log(db, acao="Desbloquear Usuário", detalhes=f"Usuário {user.username} desbloqueado pelo admin.", usuario_id=user_id)
    return {"ok": True}


from pydantic import BaseModel
from fastapi import Body

# Resetar senha
@router.post("/api/v1/admin/usuarios/{user_id}/resetar_senha")
def resetar_senha_usuario(user_id: int, nova_senha: str = Body(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return JSONResponse(status_code=404, content={"error": "Usuário não encontrado"})
    user.set_password(nova_senha)
    db.commit()
    registrar_log(db, acao="Resetar Senha", detalhes=f"Senha do usuário {user.username} resetada pelo admin.", usuario_id=user_id)
    return {"ok": True}


# Editar usuário via JSON
class UserEditRequest(BaseModel):
    nome: str
    email: str
    username: str = None
    tipo: str
    plano: str = "basico"
    dias_acesso: str = None

@router.put("/api/v1/admin/usuarios/{user_id}")
def editar_usuario(
    user_id: int,
    req: UserEditRequest = Body(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    user.full_name = req.nome
    user.email = req.email
    if req.username:
        user.username = req.username
    user.user_type = req.tipo
    user.plano = req.plano
    if req.dias_acesso is not None:
        user.dias_acesso = req.dias_acesso
    db.commit()
    db.refresh(user)
    return {"success": True}

@router.get("/admin/usuarios", response_class=HTMLResponse)
def admin_usuarios(request: Request, db: Session = Depends(get_db)):
    admin_auth = request.cookies.get("admin_auth")
    if admin_auth != "ok":
        return RedirectResponse(url="/admin/login", status_code=302)
    return templates.TemplateResponse("admin/usuarios.html", {"request": request})

@router.get("/admin/relatorios", response_class=HTMLResponse)
def admin_relatorios(request: Request):
    admin_auth = request.cookies.get("admin_auth")
    if admin_auth != "ok":
        return RedirectResponse(url="/admin/login", status_code=302)
    return templates.TemplateResponse("admin/relatorios.html", {"request": request})

@router.get("/admin/configuracoes", response_class=HTMLResponse)
def admin_configuracoes(request: Request):
    admin_auth = request.cookies.get("admin_auth")
    if admin_auth != "ok":
        return RedirectResponse(url="/admin/login", status_code=302)
    return templates.TemplateResponse("admin/configuracoes.html", {"request": request})

@router.get("/admin/logs", response_class=HTMLResponse)
def admin_logs(request: Request):
    admin_auth = request.cookies.get("admin_auth")
    if admin_auth != "ok":
        return RedirectResponse(url="/admin/login", status_code=302)
    return templates.TemplateResponse("admin/logs.html", {"request": request})

# --- Rotas de autenticação admin ---
@router.get("/admin/login", response_class=HTMLResponse)
def admin_login(request: Request):
    return templates.TemplateResponse("admin/login.html", {"request": request})

@router.post("/admin/login")
def admin_login_post(request: Request, username_or_email: str = Form(...), password: str = Form(...)):
    # Login fixo para Admin/admin123
    if username_or_email.lower() == 'admin' and password == 'admin123':
        response = RedirectResponse(url="/admin/dashboard", status_code=302)
        response.set_cookie(key="admin_auth", value="ok", httponly=True, path="/", samesite="lax")
        # Força o cookie para todo o domínio e path, mesmo se o frontend não pedir
        return response
    # Login via banco
    from app.core.security import verify_password
    from app.core.database import get_db
    db = next(get_db())
    user = db.query(User).filter(
        (User.username == username_or_email) | (User.email == username_or_email)
    ).first()
    if user and user.user_type == "admin" and verify_password(password, user.hashed_password):
        response = RedirectResponse(url="/admin/dashboard", status_code=302)
        response.set_cookie(key="admin_auth", value="ok", httponly=True, path="/", samesite="lax")
        return response
    # Mostra erro claro se o login falhar
    return templates.TemplateResponse("admin/login.html", {"request": request, "erro": "Usuário ou senha incorretos! (debug: login='{}', senha='{}')".format(username_or_email, password)})

@router.get("/admin/logout")
def admin_logout(request: Request):
    response = RedirectResponse(url="/admin/login", status_code=302)
    response.delete_cookie(key="admin_auth")
    return response

# --- Painel principal ---
@router.get("/admin/dashboard", response_class=HTMLResponse)
def admin_dashboard(request: Request):
    admin_auth = request.cookies.get("admin_auth")
    if admin_auth != "ok":
        return RedirectResponse(url="/admin/login", status_code=302)
    return templates.TemplateResponse("admin/dashboard.html", {"request": request})

# --- Endpoints REST para dashboard ---
import os
import json

@router.get("/api/v1/admin/usuarios")
def listar_usuarios(request: Request, db: Session = Depends(get_db)):
    admin_auth = request.cookies.get("admin_auth")
    if admin_auth != "ok":
        return JSONResponse(status_code=401, content={"error": "Não autorizado"})
    try:
        # 1. Sincronizar uploads/usuarios com banco (mantém para garantir consistência)
        uploads_dir = os.path.join(os.getcwd(), "uploads", "usuarios")
        if os.path.exists(uploads_dir):
            for entry in os.listdir(uploads_dir):
                entry_path = os.path.join(uploads_dir, entry)
                if "@" in entry:
                    # Caso 1: subpasta com dados.json
                    if os.path.isdir(entry_path):
                        email = entry.split("_")[0] if "_" in entry else entry
                        user = db.query(User).filter(User.email == email).first()
                        if not user:
                            dados_path = os.path.join(entry_path, "dados.json")
                            nome = email
                            username = email.split("@")[0]
                            if os.path.exists(dados_path):
                                try:
                                    with open(dados_path, "r", encoding="utf-8") as f:
                                        dados = json.load(f)
                                        nome = dados.get("nome", email)
                                        username = dados.get("username", username)
                                except Exception:
                                    pass
                            if not username:
                                username = email.split("@")[0]
                            if db.query(User).filter(User.username == username).first():
                                username = f"{username}_{os.urandom(3).hex()}"
                            if not username:
                                print(f"[ERRO] Não foi possível definir username para o e-mail {email}")
                                continue
                            novo_user = User(full_name=nome, email=email, username=username, user_type="cliente", plano="basico")
                            novo_user.set_password("123456")
                            print(f"[IMPORTAÇÃO] Usuário criado a partir de subpasta: {email} | username: {username}")
                            try:
                                db.add(novo_user)
                                db.commit()
                            except Exception as e:
                                db.rollback()
                                print(f"[ERRO] Falha ao criar usuário {email}: {e}")
                    # Caso 2: arquivo de imagem solto (jpg/jpeg/png)
                    elif entry.lower().endswith((".jpg", ".jpeg", ".png")):
                        # Extrair e-mail do nome do arquivo, removendo sufixos como _foto, _perfil, etc
                        base = entry.rsplit('.', 1)[0]
                        if '_' in base:
                            email = base.split('_')[0]
                        else:
                            email = base
                        # garantir que seja um e-mail válido
                        if '@' not in email:
                            continue
                        user = db.query(User).filter(User.email == email).first()
                        if not user:
                            nome = email
                            username = email.split("@")[0]
                            if not username:
                                username = email.split("@")[-1]
                            if db.query(User).filter(User.username == username).first():
                                username = f"{username}_{os.urandom(3).hex()}"
                            if not username:
                                print(f"[ERRO] Não foi possível definir username para o e-mail {email}")
                                continue
                            novo_user = User(full_name=nome, email=email, username=username, user_type="cliente", plano="basico")
                            novo_user.set_password("123456")
                            print(f"[IMPORTAÇÃO] Usuário criado a partir de arquivo de imagem: {email} | username: {username}")
                            try:
                                db.add(novo_user)
                                db.commit()
                            except Exception as e:
                                db.rollback()
                                print(f"[ERRO] Falha ao criar usuário {email}: {e}")
        # 2. Listar apenas empresas com anúncios
        from app.models.anuncio import Anuncio
        usuarios = db.query(User).all()
        result = []
        for u in usuarios:
            anuncios = db.query(Anuncio).filter(Anuncio.guia_id == u.id).all()
            plano = getattr(u, 'plano', None) or 'basico'
            status_pagamento = getattr(u, 'status_pagamento', None)
            if status_pagamento is None:
                status_pagamento = False
            # garantir campos obrigatórios para o frontend
            anuncios_info = [{
                "id": a.id,
                "titulo": a.titulo,
                "tipo_evento": a.tipo_evento,
                "data_evento": str(a.data_evento) if a.data_evento else None,
                "imagens": a.imagens if hasattr(a, 'imagens') else [],
                "descricao": a.descricao if hasattr(a, 'descricao') else ''
            } for a in anuncios]
            result.append({
                "id": u.id,
                "nome": getattr(u, 'full_name', u.username),
                "full_name": getattr(u, 'full_name', u.username),
                "tipo": getattr(u, 'user_type', '-'),
                "user_type": getattr(u, 'user_type', '-'),
                "email": u.email,
                "username": u.username,
                "plano": plano,
                "status_pagamento": status_pagamento,
                "qtd_anuncios": len(anuncios),
                "anuncios": anuncios_info,
                "ativo": getattr(u, 'is_active', True),
                "is_active": getattr(u, 'is_active', True),
                "is_verified": getattr(u, 'is_verified', False),
                "phone": getattr(u, 'phone', None),
                "document": getattr(u, 'document', None),
                "avatar_url": getattr(u, 'avatar_url', None),
                "created_at": str(getattr(u, 'created_at', '')),
                "updated_at": str(getattr(u, 'updated_at', '')),
                "dias_acesso": getattr(u, 'dias_acesso', None)
            })
        return result
    except Exception as e:
        import traceback
        print('ERRO NO ENDPOINT /api/v1/admin/usuarios:')
        print(traceback.format_exc())
        return JSONResponse(status_code=500, content={"error": str(e), "traceback": traceback.format_exc()})

@router.post("/api/v1/admin/usuarios")
def criar_usuario(
    nome: str = Form(...),
    email: str = Form(...),
    username: str = Form(...),
    tipo: str = Form(...),
    senha: str = Form(...),
    plano: str = Form("basico"),
    status_pagamento: str = Form("pendente"),
    db: Session = Depends(get_db)
):
    user = User(full_name=nome, email=email, username=username, user_type=tipo, plano=plano)
    user.set_password(senha)
    # status_pagamento: string para bool
    if status_pagamento == "pago":
        user.status_pagamento = True
    else:
        user.status_pagamento = False
    db.add(user)
    db.commit()
    db.refresh(user)
    registrar_log(db, acao="Criar Usuário", detalhes=f"Usuário {user.username} criado pelo admin.", usuario_id=user.id)
    return {"ok": True, "id": user.id}

@router.put("/api/v1/admin/usuarios/{user_id}")
def editar_usuario(
    user_id: int,
    nome: str = Form(...),
    email: str = Form(...),
    tipo: str = Form(...),
    plano: str = Form("basico"),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "Usuário não encontrado")
    user.full_name = nome
    user.email = email
    user.user_type = tipo
    user.plano = plano
    db.commit()
    registrar_log(db, acao="Editar Usuário", detalhes=f"Usuário {user.username} editado pelo admin.", usuario_id=user.id)
    return {"ok": True}

@router.delete("/api/v1/admin/usuarios/{user_id}")
def remover_usuario(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "Usuário não encontrado")
    db.delete(user)
    db.commit()
    registrar_log(db, acao="Remover Usuário", detalhes=f"Usuário {user.username} removido pelo admin.", usuario_id=user.id)
    return {"ok": True}

# --- Pagamentos Inter ---
@router.get("/api/v1/admin/pagamentos")
def listar_pagamentos(request: Request, db: Session = Depends(get_db)):
    admin_auth = request.cookies.get("admin_auth")
    if admin_auth != "ok":
        return JSONResponse(status_code=401, content={"error": "Não autorizado"})
    pagamentos = listar_pagamentos_inter()
    return pagamentos

# --- Logs/Ações ---
@router.get("/api/v1/admin/logs")
def listar_logs(request: Request, db: Session = Depends(get_db)):
    admin_auth = request.cookies.get("admin_auth")
    if admin_auth != "ok":
        return JSONResponse(status_code=401, content={"error": "Não autorizado"})
    from app.models.log import Log
    logs = db.query(Log).order_by(Log.data.desc()).limit(100).all()
    result = []
    for log in logs:
        usuario = log.usuario
        usuario_info = None
        if usuario:
            usuario_info = {
                "id": usuario.id,
                "username": usuario.username,
                "full_name": usuario.full_name,
                "email": usuario.email
            }
        result.append({
            "data": log.data.isoformat() if log.data else None,
            "usuario": usuario_info,
            "acao": log.acao,
            "detalhes": log.detalhes,
            "ip": log.ip
        })
    return result
