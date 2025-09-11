# Imports principais
from fastapi import FastAPI, Request, Depends, status, HTTPException, Form, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.authentication import AuthenticationMiddleware
from starlette.middleware.sessions import SessionMiddleware
from starlette.authentication import AuthenticationBackend, AuthCredentials, SimpleUser
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.database import engine, Base, get_db
from app.core.static import setup_static_files
from pathlib import Path

from starlette.authentication import AuthenticationBackend, AuthCredentials, SimpleUser
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.database import engine, Base, get_db
from app.core.static import setup_static_files
from pathlib import Path

# Inicializar a aplicação FastAPI
app = FastAPI(
    title="Turist - Sistema de Turismo",
    description="Sistema completo de gestão de passeios turísticos",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Initialize templates here for job platform
templates = Jinja2Templates(directory="templates")

# Job platform test route - add immediately
@app.get("/test-job-platform")
async def test_job_platform():
    return {"message": "Job platform is working!", "status": "ok"}

# Job platform homepage route
@app.get("/meu-free")
async def job_platform_home(request: Request):
    return templates.TemplateResponse("job_platform.html", {"request": request})

# Direct API route for jobs (bypassing router for testing)
@app.get("/jobs-api")
async def get_jobs_direct(db: Session = Depends(get_db)):
    from app.models.job_posting import JobPosting
    jobs = db.query(JobPosting).limit(10).all()
    jobs_data = []
    for job in jobs:
        jobs_data.append({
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
            "created_at": job.created_at.isoformat() if job.created_at else None
        })
    return {"jobs": jobs_data, "count": len(jobs_data)}

# Importar e incluir os routers
from app.api.v1.endpoints import anuncios_list
from app.api.v1.endpoints import job_postings
from app.api.v1.endpoints import meu_free

app.include_router(
    anuncios_list.router,
    prefix="/anuncios",
    tags=["anuncios"]
)

# Job platform routes
app.include_router(
    job_postings.router,
    prefix="/api/v1",
    tags=["job_postings"]
)

# MeuFree demo route
app.include_router(
    meu_free.router,
    prefix="/meu-free",
    tags=["meu_free"]
)

# Configurar sistema de arquivos estáticos
setup_static_files(app)

# Rota para favicon.ico
from fastapi.responses import FileResponse
@app.get('/favicon.ico', include_in_schema=False)
async def favicon():
    return FileResponse('static/favicon.ico')

# Configurar Session Middleware
app.add_middleware(
    SessionMiddleware,
    secret_key="your-secret-key-123",  # Substitua por uma chave secreta segura
    session_cookie="session"
)

# Configurar Jinja2Templates
templates = Jinja2Templates(directory="templates")

# Rota de login do hóspede
@app.get("/hospede/login.html", response_class=HTMLResponse)
async def hospede_login(request: Request):
    return templates.TemplateResponse("hospede/login.html", {"request": request})
# ...existing code...
# ...existing code...
# ...existing code...
# ...existing code...
# ...existing code...


# As rotas de seleção de login e registro devem estar no final do arquivo, após a definição do app e dos templates.
# Mover para antes do if __name__ == "__main__":
from fastapi import FastAPI, Request, Depends, status, HTTPException, Form, UploadFile, File
from starlette.middleware.authentication import AuthenticationMiddleware
from starlette.authentication import AuthenticationBackend, AuthCredentials, SimpleUser
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.database import engine, Base, get_db
from app.api.v1.endpoints import (
    auth,
    users,
    passeios,
    reservas,
    pagamentos,
    notificacoes,
    relatorios,
    frotistas
)
from app.api.v1.endpoints.cliente_perfil import router as cliente_perfil_router
from app.api.v1.endpoints.cliente_editar_perfil import router as cliente_editar_perfil_router
from app.api.v1.endpoints.quartos import router as quartos_router
from app.api.v1.endpoints.anuncios import router as anuncios_router
from app.api.v1.endpoints.anuncios_html import router as anuncios_html_router
from app.api.v1.endpoints.cliente import router as cliente_router
from app.api.v1.endpoints.hospede import router as hospede_router
from app.api.v1.endpoints.interacoes import router as interacoes_router
from app.api.v1.endpoints import admin as admin_router
from app.api.v1.endpoints.relatorios_hospede import router as relatorios_hospede_router
from app.api.v1.endpoints.register_hospede import router as register_hospede_router
import app.models
from app.api.v1.endpoints.pagamento_empresa import router as pagamento_empresa_router
from app.api.v1.endpoints.reserva_hospedagem import router as reserva_hospedagem_router


import os
import shutil


# Inicializar a aplicação FastAPI (apenas uma vez!)
app = FastAPI(
    title="Turist - Sistema de Turismo",
    description="Sistema completo de gestão de passeios turísticos",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Rota para página de pagamento da empresa
from fastapi.responses import HTMLResponse

# Certifique-se que a definição do app está ANTES das rotas decoradas
# ...existing code...

@app.get("/pagamento_empresa.html", response_class=HTMLResponse)
async def pagamento_empresa(request: Request):
    return templates.TemplateResponse("pagamento_empresa.html", {"request": request})

app.include_router(register_hospede_router, prefix="/register")
app.include_router(pagamento_empresa_router)
app.include_router(reserva_hospedagem_router, prefix="/api/v1/reservas", tags=["reservas_hospedagem"])
# Middleware de autenticação universal
class SimpleAuthBackend(AuthenticationBackend):
    async def authenticate(self, request):
        # Tenta pegar user_id do cookie (adaptável para sessão/JWT)
        user_id = request.cookies.get("user_id")
        if user_id:
            return AuthCredentials(["authenticated"]), SimpleUser(str(user_id))
        return None

app.add_middleware(AuthenticationMiddleware, backend=SimpleAuthBackend())

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=getattr(settings, "ALLOWED_ORIGINS", ["*"]),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar arquivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# Configurar Jinja2Templates
templates = Jinja2Templates(directory="templates")

# Criar tabelas do banco de dados
Base.metadata.create_all(bind=engine)

# Garantir que o usuário admin existe no banco
from app.models.user import User, UserType
from app.core.security import get_password_hash
def garantir_admin():
    from sqlalchemy.orm import Session
    session = Session(bind=engine)
    admin = session.query(User).filter(User.id == 1).first()
    if not admin:
        admin = User(
            id=1,
            username="Admin",
            full_name="Administrador",
            email="admin@admin.com",
            hashed_password=get_password_hash("admin123"),
            user_type=UserType.ADMIN.value,
            is_active=True,
            is_verified=True
        )
        session.add(admin)
        session.commit()
    session.close()
garantir_admin()

# Rota para perfil do usuário logado
@app.get("/hospede/perfil.html", response_class=HTMLResponse)
async def perfil_usuario(request: Request, db: Session = Depends(get_db)):
    user_id = request.cookies.get("user_id")
    usuario = None
    if user_id:
        from app.models.user import User
        usuario = db.query(User).filter(User.id == int(user_id)).first()
    return templates.TemplateResponse("hospede/perfil.html", {"request": request, "usuario": usuario})
# Rota HTML para dashboard do hóspede (deve vir após a criação do app)
from fastapi.templating import Jinja2Templates
templates = Jinja2Templates(directory="templates")

# Importação direta dos modelos necessários
from app.models.anuncio_quarto import AnuncioQuarto
from app.models.anuncio import Anuncio
from app.models.notificacao import Notificacao

@app.get("/hospede/dashboard", response_class=HTMLResponse)
def hospede_dashboard(request: Request, db: Session = Depends(get_db)):
    # Buscar anúncios por categoria
    hospedagens = db.query(AnuncioQuarto).filter(AnuncioQuarto.tipos.contains(["hospedagem"])).all()
    passeios = db.query(Anuncio).filter(Anuncio.tipos.contains(["passeio"])).all()
    frotistas = db.query(AnuncioQuarto).filter(AnuncioQuarto.tipos.contains(["frotista"])).all()
    guias_agencias = db.query(Anuncio).filter(Anuncio.tipos.contains(["guia"]) | Anuncio.tipos.contains(["agencia"])).all()
    # Buscar notificações do hóspede (exemplo: notificações recentes)
    user_id = request.cookies.get("user_id")
    notificacoes = []
    user = None
    if user_id:
        notificacoes = db.query(Notificacao).filter(Notificacao.usuario_id == int(user_id)).order_by(Notificacao.criada_em.desc()).limit(10).all()
        from app.models.user import User
        user = db.query(User).filter(User.id == int(user_id)).first()
    
    # Buscar interações de clientes (reservas)
    from app.models.reserva import Reserva
    from datetime import datetime, timedelta
    limite_data = datetime.utcnow() - timedelta(days=90)
    interacoes_clientes = db.query(Reserva).filter(
        (Reserva.data_reserva == None) | (Reserva.data_reserva >= limite_data)
    ).order_by(Reserva.id.desc()).limit(100).all()
    
    return templates.TemplateResponse(
        "hospede/dashboard.html",
        {
            "request": request,
            "user": user,
            "hospedagens": hospedagens,
            "passeios": passeios,
            "frotistas": frotistas,
            "guias_agencias": guias_agencias,
            "notificacoes": notificacoes,
            "interacoes_clientes": interacoes_clientes
        }
    )
# Incluir rotas da API
app.include_router(auth.router, prefix="/api/v1/auth", tags=["autenticação"])
app.include_router(users.router, prefix="/api/v1/users", tags=["usuários"])
app.include_router(passeios.router, prefix="/api/v1/passeios", tags=["passeios"])
app.include_router(reservas.router, prefix="/api/v1/reservas", tags=["reservas"])
app.include_router(pagamentos.router, prefix="/api/v1/pagamentos", tags=["pagamentos"])
app.include_router(notificacoes.router, prefix="/api/v1/notificacoes", tags=["notificações"])
app.include_router(relatorios.router, prefix="/api/v1/relatorios", tags=["relatórios"])
app.include_router(quartos_router, prefix="/api/v1/quartos", tags=["quartos"])
app.include_router(frotistas.router, prefix="/api/v1/frotistas", tags=["frotistas"])
app.include_router(cliente_perfil_router)
app.include_router(cliente_editar_perfil_router)
app.include_router(anuncios_router, prefix="/api/v1/anuncios", tags=["anúncios"])
app.include_router(anuncios_html_router)  # Para rotas HTML amigáveis
app.include_router(cliente_router, prefix="/api/v1/clientes", tags=["clientes"])
app.include_router(cliente_router)
app.include_router(hospede_router, prefix="/api/v1/hospedes", tags=["hospedes"])
app.include_router(interacoes_router, prefix="/api/v1/interacoes", tags=["interações"]) 

app.include_router(relatorios_hospede_router)
app.include_router(admin_router.router)


# Função e rotas protegidas do admin (depois do app, templates e get_db definidos)
def is_admin(request: Request, db: Session):
    user_id = request.cookies.get("user_id")
    if not user_id:
        return False
    from app.models.user import User
    user = db.query(User).filter(User.id == int(user_id)).first()
    return user and user.user_type == "admin"



# Rota para cadastro de cliente
from fastapi import Form, UploadFile, File
from fastapi.responses import RedirectResponse
import os
import shutil

@app.post("/register/cliente")
async def register_cliente(
    request: Request,
    username: str = Form(...),
    full_name: str = Form(...),
    email: str = Form(...),
    telefone: str = Form(...),
    password: str = Form(...),
    foto_perfil: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    # Salvar foto
    foto_path = None
    if foto_perfil:
        upload_dir = os.path.join("uploads", "usuarios")
        os.makedirs(upload_dir, exist_ok=True)
        foto_path = os.path.join(upload_dir, f"{email}_foto{os.path.splitext(foto_perfil.filename)[-1]}")
        with open(foto_path, "wb") as buffer:
            shutil.copyfileobj(foto_perfil.file, buffer)


    from app.models.user import User
    # Verifica se o e-mail já está cadastrado
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        return templates.TemplateResponse("cliente/register.html", {"request": request, "error": "E-mail já cadastrado."})
    try:
        user = User(
            username=username,
            full_name=full_name,
            email=email,
            phone=telefone,
            hashed_password=password,  # Ideal: hash a senha!
            avatar_url=foto_path,
            user_type="cliente"
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    except Exception as e:
        db.rollback()
        if 'UNIQUE constraint failed: users.email' in str(e):
            return templates.TemplateResponse("cliente/register.html", {"request": request, "error": "E-mail já cadastrado."})
        if 'NOT NULL constraint failed: users.user_type' in str(e):
            return templates.TemplateResponse("cliente/register.html", {"request": request, "error": "Tipo de usuário não informado."})
        return templates.TemplateResponse("cliente/register.html", {"request": request, "error": f"Erro ao cadastrar usuário: {str(e)}"})


    response = RedirectResponse(url="/cliente/dashboard", status_code=303)
    return response

# Rotas de registro e login para cada tipo de usuário (fora de qualquer função)
@app.get("/guia/register", response_class=HTMLResponse)
async def guia_register(request: Request):
    return templates.TemplateResponse("guia/register.html", {"request": request})

@app.get("/frotista/register", response_class=HTMLResponse)
async def frotista_register(request: Request):
    return templates.TemplateResponse("frotista/register.html", {"request": request})

@app.get("/hospede/register", response_class=HTMLResponse)
async def hospede_register(request: Request):
    return templates.TemplateResponse("hospede/register.html", {"request": request})

@app.get("/cliente/login", response_class=HTMLResponse)
async def cliente_login(request: Request):
    return templates.TemplateResponse("cliente/login.html", {"request": request})

@app.get("/guia/login", response_class=HTMLResponse)
async def guia_login(request: Request):
    return templates.TemplateResponse("guia/login.html", {"request": request})

@app.get("/frotista/login", response_class=HTMLResponse)
async def frotista_login(request: Request):
    return templates.TemplateResponse("frotista/login.html", {"request": request})

@app.get("/hospede/login", response_class=HTMLResponse)
async def hospede_login(request: Request):
    return templates.TemplateResponse("hospede/login.html", {"request": request})

@app.get("/cliente/dashboard", response_class=HTMLResponse)
async def cliente_dashboard(request: Request):
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url="/cliente/home", status_code=302)
    
@app.get("/cliente/home", response_class=HTMLResponse)
async def cliente_home(request: Request):
    return templates.TemplateResponse("cliente/home.html", {"request": request})

# Rotas de categorias (cliente)
# Estas rotas renderizam páginas específicas que também reutilizam o JS central
# para buscar os anúncios por categoria a partir da API /api/v1/anuncios/todos
@app.get("/cliente/hospedagens", response_class=HTMLResponse)
async def cliente_hospedagens(request: Request):
    return templates.TemplateResponse("cliente/hospedagens.html", {"request": request})

@app.get("/cliente/frotistas", response_class=HTMLResponse)
async def cliente_frotistas(request: Request):
    return templates.TemplateResponse("cliente/frotistas.html", {"request": request})

@app.get("/cliente/guias", response_class=HTMLResponse)
async def cliente_guias(request: Request):
    return templates.TemplateResponse("cliente/guias.html", {"request": request})

    @app.get("/guia/dashboard", response_class=HTMLResponse)
    async def guia_dashboard(request: Request, db: Session = Depends(get_db)):
        from app.models.passeio import Passeio
        from app.models.reserva import Reserva
        from app.models.user import User
        # Aqui deveria usar o usuário autenticado, mas para exemplo pega todos os passeios
        passeios = db.query(Passeio).all()
        # Agendamentos: reservas associadas a passeios
        agendamentos = []
        reservas = db.query(Reserva).all()
        for r in reservas:
            passeio = db.query(Passeio).filter(Passeio.id == r.passeio_id).first()
            cliente = db.query(User).filter(User.id == r.cliente_id).first()
            agendamentos.append({
                "cliente_nome": cliente.full_name if cliente else '-',
                "passeio_titulo": passeio.titulo if passeio else '-',
                "data": r.check_in.strftime('%d/%m/%Y') if r.check_in else '-',
                "status": r.status
            })
        return templates.TemplateResponse("guia/dashboard.html", {"request": request, "passeios": passeios, "agendamentos": agendamentos})

    @app.get("/frotista/dashboard", response_class=HTMLResponse)
    async def frotista_dashboard(request: Request, db: Session = Depends(get_db)):
        from app.models.passeio import Passeio, Veiculo
        # Aqui deveria usar o usuário autenticado, mas para exemplo pega todos os veículos e passeios
        veiculos = db.query(Veiculo).all()
        passeios = db.query(Passeio).all()
        return templates.TemplateResponse("frotista/dashboard.html", {"request": request, "veiculos": veiculos, "passeios": passeios})



# Rota global para o dashboard do hóspede
@app.get("/hospede/dashboard", response_class=HTMLResponse)
async def hospede_dashboard(request: Request, db: Session = Depends(get_db)):
    from app.models.user import User
    from app.models.reserva import Reserva
    from app.models.passeio import Veiculo
    from datetime import datetime
    clientes = db.query(User).filter(User.user_type == "cliente").all()
    reservas = db.query(Reserva).all()
    frotistas = db.query(User).filter(User.user_type == "frotista").all()
    veiculos = db.query(Veiculo).all()
    hospedes = []
    hoje = datetime.now().date()
    total_hospedados = 0
    for c in clientes:
        reservas_cliente = [r for r in reservas if r.cliente_id == c.id]
        for r in reservas_cliente:
            if r.check_in and r.check_out and r.status in ("confirmada", "pago", "concluida"):
                if r.check_in.date() <= hoje <= r.check_out.date():
                    total_hospedados += 1
            hospedes.append({
                "nome": c.full_name,
                "email": c.email,
                "telefone": c.phone or "-",
                "quarto": r.observacoes or "-",
                "check_in": r.check_in.strftime('%d/%m/%Y') if r.check_in else '-',
                "check_out": r.check_out.strftime('%d/%m/%Y') if r.check_out else '-',
                "status": r.status,
                "codigo_reserva": r.codigo_reserva
            })
    # Monta lista de frotistas para a tabela
    frotistas_tabela = []
    for f in frotistas:
        veiculo = next((v for v in veiculos if v.frotista_id == f.id), None)
        frotistas_tabela.append({
            "id": f.id,
            "nome_frota": f.full_name,
            "veiculo": veiculo.modelo if veiculo else "-"
        })

    # Pega nome do usuário logado pelo cookie user_id (qualquer tipo de usuário)
    usuario_nome = None
    user_id = request.cookies.get("user_id")
    if user_id:
        usuario = db.query(User).filter(User.id == int(user_id)).first()
        if usuario:
            usuario_nome = usuario.full_name

    return templates.TemplateResponse(
        "hospede/dashboard.html",
        {
            "request": request,
            "hospedes": hospedes,
            "total_hospedados": total_hospedados,
            "frotistas": frotistas_tabela,
            "usuario_nome": usuario_nome
        }
    )

@app.get("/reservas", response_class=HTMLResponse)
async def reservas(request: Request):
    return templates.TemplateResponse("reservas.html", {"request": request})

@app.get("/anuncios", response_class=HTMLResponse)
async def anuncios(request: Request, db: Session = Depends(get_db)):
    # Exemplo: pegar usuário autenticado da sessão/cookie (ajuste conforme seu auth real)
    user_id = request.cookies.get("user_id")
    user_plano = "basico"
    status_pagamento = False
    user_tipo = "hospede"
    if user_id:
        from app.models.user import User
        user = db.query(User).filter(User.id == int(user_id)).first()
        if user:
            user_plano = getattr(user, "plano", "basico")
            status_pagamento = getattr(user, "status_pagamento", False)
            user_tipo = getattr(user, "user_type", "hospede")
    return templates.TemplateResponse(
        "anuncios.html",
        {
            "request": request,
            "user_plano": user_plano,
            "status_pagamento": status_pagamento,
            "user_tipo": user_tipo,
        },
    )

@app.get("/hospede/anuncio", response_class=HTMLResponse)
async def hospede_anuncio(request: Request):
    return templates.TemplateResponse("hospede/anuncio.html", {"request": request})

@app.get("/clientes", response_class=HTMLResponse)
async def clientes(request: Request, db: Session = Depends(get_db)):
    from app.models.user import User
    from app.models.reserva import Reserva
    from datetime import datetime, timedelta
    # Apagar reservas com check_out há mais de 5 dias
    agora = datetime.now()
    expiradas = db.query(Reserva).filter(
        Reserva.check_out != None,
        Reserva.check_out < (agora - timedelta(days=5))
    ).all()
    for reserva in expiradas:
        db.delete(reserva)
    if expiradas:
        db.commit()
    clientes = db.query(User).filter(User.user_type == "cliente").all()
    reservas = db.query(Reserva).all()
    hospedes = []
    for c in clientes:
        reservas_cliente = [r for r in reservas if r.cliente_id == c.id]
        for r in reservas_cliente:
            hospedes.append({
                "nome": c.full_name,
                "email": c.email,
                "telefone": c.phone or "-",
                "quarto": r.observacoes or "-",
                "check_in": r.check_in.strftime('%d/%m/%Y') if r.check_in else '-',
                "check_out": r.check_out.strftime('%d/%m/%Y') if r.check_out else '-',
                "status": r.status,
                "codigo_reserva": r.codigo_reserva
            })
    return templates.TemplateResponse("hospede/clientes.html", {"request": request, "hospedes": hospedes})

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "turist-api"}

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


from fastapi import Body
from fastapi.responses import JSONResponse






# Rotas de seleção de login e registro (deve ser no final do arquivo, antes do if __name__ == "__main__")
@app.get("/login_select", response_class=HTMLResponse)
async def login_select(request: Request):
    return templates.TemplateResponse("login_select.html", {"request": request})

@app.get("/register_select", response_class=HTMLResponse)
async def register_select(request: Request):
    return templates.TemplateResponse("register_select.html", {"request": request})

@app.get("/login", response_class=HTMLResponse)
async def login(request: Request):
    return RedirectResponse(url="/login_select", status_code=302)


if __name__ == "__main__":
    import uvicorn
    print("Rotas registradas:")
    for route in app.routes:
        print(f"{route.path} -> {route.name}")
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
