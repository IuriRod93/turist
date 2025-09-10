
from fastapi import APIRouter, Depends, HTTPException, status, Body
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.reserva import Reserva, StatusReserva
from app.schemas.reserva import ReservaCreate, ReservaResponse
from typing import List
import datetime
from sqlalchemy.sql import func
from app.models.user import User
from app.models.notificacao import Notificacao
from app.models.passeio import Passeio, Disponibilidade
import uuid
import re
import random

router = APIRouter()

@router.get("/guia/{guia_id}", response_model=List[ReservaResponse])
def listar_reservas_guia(guia_id: int, db: Session = Depends(get_db)):
    # Busca todas as reservas cujos passeios pertencem ao guia/agência
    from datetime import datetime, timedelta
    reservas = db.query(Reserva).join(Passeio).filter(Passeio.guia_id == guia_id).all()
    hoje = datetime.utcnow().date()
    reservas_validas = []
    for r in reservas:
        # Tenta pegar a data do evento/passeio
        data_evento = None
        if r.passeio and hasattr(r.passeio, 'data_evento') and r.passeio.data_evento:
            data_evento = r.passeio.data_evento
        elif r.disponibilidade and hasattr(r.disponibilidade, 'data_hora') and r.disponibilidade.data_hora:
            data_evento = r.disponibilidade.data_hora.date()
        # Se não tem data, mantém
        if not data_evento:
            reservas_validas.append(r)
            continue
        # Se já passou de 7 dias após o evento, apaga
        if (hoje - data_evento).days > 7:
            db.delete(r)
            db.commit()
        else:
            reservas_validas.append(r)
    return reservas_validas


from app.schemas.reserva import ReservaComWhatsappResponse
@router.post("/", response_model=ReservaComWhatsappResponse, status_code=201)
def criar_reserva(
    reserva: dict = Body(...),
    db: Session = Depends(get_db)
):
    print("[DEBUG] Dados recebidos para reserva:", reserva)
    # FLUXO HOTEL/FROTA
    if all(k in reserva for k in ("nome_cliente", "email_cliente", "quarto")):
        email = reserva["email_cliente"]
        if not re.match(r"^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$", email):
            raise HTTPException(status_code=400, detail="E-mail inválido.")
        data_entrada = reserva.get("data_entrada")
        data_saida = reserva.get("data_saida")
        hoje = datetime.datetime.utcnow().date()
        if data_entrada and data_saida:
            try:
                data_entrada = datetime.datetime.fromisoformat(data_entrada)
                data_saida = datetime.datetime.fromisoformat(data_saida)
                if data_entrada.date() < hoje:
                    raise HTTPException(status_code=400, detail="A data de entrada deve ser hoje ou futura.")
                if data_saida <= data_entrada:
                    raise HTTPException(status_code=400, detail="A data de saída deve ser posterior à data de entrada.")
            except Exception:
                raise HTTPException(status_code=400, detail="Datas inválidas.")
        else:
            data_entrada = None
            data_saida = None
        cli = db.query(User).filter(User.user_type == "cliente").first()
        if not cli:
            cli = User(
                email="cliente@turist.com",
                username="cliente_turist",
                full_name="Cliente Turist",
                hashed_password="not-used",
                user_type="cliente",
                is_active=True,
                is_verified=False,
            )
            db.add(cli)
            db.commit()
            db.refresh(cli)
        pas = db.query(Passeio).first()
        if not pas:
            pas = Passeio(
                titulo="Hospedagem",
                descricao="Reserva de hospedagem",
                preco_base=0,
                guia_id=cli.id,
            )
            db.add(pas)
            db.commit()
            db.refresh(pas)
        from app.models.passeio import Disponibilidade
        disp = db.query(Disponibilidade).filter(Disponibilidade.passeio_id == pas.id).first()
        if not disp:
            disp = Disponibilidade(
                passeio_id=pas.id,
                data_hora=datetime.datetime.utcnow(),
                vagas_disponiveis=100,
                preco_especial=0,
                ativo=True
            )
            db.add(disp)
            db.commit()
            db.refresh(disp)
        now = datetime.datetime.utcnow()
        random_part = str(random.randint(1000, 9999))
        codigo_reserva = f"RES{now.strftime('%Y%m%d%H%M%S')}{random_part}"
        obs = f"Reserva de hotel para o quarto {reserva['quarto']}"
        # Buscar valor do anúncio se houver
        valor_reserva = 0
        if 'anuncio_id' in reserva:
            from app.models.anuncio import Anuncio
            anuncio = db.query(Anuncio).filter(Anuncio.id == reserva['anuncio_id']).first()
            if anuncio and anuncio.preco:
                valor_reserva = anuncio.preco
        elif pas and hasattr(pas, 'preco_base') and pas.preco_base:
            valor_reserva = pas.preco_base
        db_reserva = Reserva(
            codigo_reserva=codigo_reserva,
            cliente_id=cli.id,
            passeio_id=pas.id,
            disponibilidade_id=disp.id,
            quantidade_pessoas=1,
            preco_total=valor_reserva,
            observacoes=obs,
            nome_cliente=reserva["nome_cliente"],
            email_cliente=email,
            check_in=data_entrada,
            check_out=data_saida,
        )
        db.add(db_reserva)
        db.commit()
        db.refresh(db_reserva)
        link_whatsapp = None
        if 'anuncio_id' in reserva:
            from app.models.anuncio import Anuncio
            anuncio = db.query(Anuncio).filter(Anuncio.id == reserva['anuncio_id']).first()
            if anuncio:
                msg = f"Nova solicitação de reserva para '{reserva['quarto']}' de {reserva['nome_cliente']} ({reserva['email_cliente']})"
                notif = Notificacao(
                    mensagem=msg,
                    usuario_id=anuncio.guia_id,
                    lida=False,
                    criada_em=datetime.datetime.utcnow()
                )
                db.add(notif)
                db.commit()
                link_whatsapp = anuncio.link_contato
        # Sempre enviar notificação para todos os hóspedes no sistema
        hospedes = db.query(User).filter(User.user_type == "hospede").all()
        
        for hospede in hospedes:
            if hospede:
                # Criar uma mensagem mais informativa e detalhada
                msg = f"Nova solicitação de reserva para '{reserva['quarto']}' de {reserva['nome_cliente']} ({reserva['email_cliente']})"
                if data_entrada and data_saida:
                    msg += f" para o período de {data_entrada.strftime('%d/%m/%Y')} a {data_saida.strftime('%d/%m/%Y')}"
                
                # Adicionar referência à reserva na notificação
                notif = Notificacao(
                    mensagem=msg,
                    usuario_id=hospede.id,
                    lida=False,
                    criada_em=datetime.datetime.utcnow()
                )
                db.add(notif)
        
        # Confirmar as alterações no banco de dados
        db.commit()
        print("[DEBUG] Reserva criada com sucesso:", db_reserva)
        return {"reserva": db_reserva, "whatsapp": link_whatsapp}

    # FLUXO PASSEIO/EVENTO
    if "passeio_id" in reserva or "disponibilidade_id" in reserva or "anuncio_id" in reserva:
        passeio_id = reserva.get("passeio_id")
        disponibilidade_id = reserva.get("disponibilidade_id")
        if not passeio_id and "anuncio_id" in reserva:
            from app.models.anuncio import Anuncio
            anuncio = db.query(Anuncio).filter(Anuncio.id == reserva["anuncio_id"]).first()
            if not anuncio:
                raise HTTPException(status_code=404, detail="Anúncio não encontrado para reserva.")
            novo_passeio = Passeio(
                titulo=anuncio.titulo,
                descricao=anuncio.descricao,
                preco_base=anuncio.preco or 0,
                local_encontro=anuncio.local,
                guia_id=anuncio.guia_id,
                imagem_principal=anuncio.imagens[0] if anuncio.imagens else None,
                imagens=anuncio.imagens,
                ativo=True
            )
            db.add(novo_passeio)
            db.commit()
            db.refresh(novo_passeio)
            passeio_id = novo_passeio.id
            from app.models.passeio import Disponibilidade
            nova_disp = Disponibilidade(
                passeio_id=passeio_id,
                data_hora=anuncio.data_evento or datetime.datetime.utcnow(),
                vagas_disponiveis=100,
                preco_especial=anuncio.preco or 0,
                ativo=True
            )
            db.add(nova_disp)
            db.commit()
            db.refresh(nova_disp)
            disponibilidade_id = nova_disp.id
        if not passeio_id or not disponibilidade_id:
            raise HTTPException(status_code=400, detail="Passeio ou disponibilidade não informados/criados.")
        cli = db.query(User).filter(User.user_type == "cliente").first()
        if not cli:
            cli = User(
                email="cliente@turist.com",
                username="cliente_turist",
                full_name="Cliente Turist",
                hashed_password="not-used",
                user_type="cliente",
                is_active=True,
                is_verified=False,
            )
            db.add(cli)
            db.commit()
            db.refresh(cli)
        now = datetime.datetime.now()
        random_part = str(random.randint(1000, 9999))
        codigo_reserva = f"RES{now.strftime('%Y%m%d%H%M%S')}{random_part}"
        # Buscar valor do anúncio/passeio se houver
        valor_reserva = 0
        if 'anuncio_id' in reserva:
            from app.models.anuncio import Anuncio
            anuncio = db.query(Anuncio).filter(Anuncio.id == reserva["anuncio_id"]).first()
            if anuncio and anuncio.preco:
                valor_reserva = anuncio.preco
        elif passeio_id:
            passeio = db.query(Passeio).filter(Passeio.id == passeio_id).first()
            if passeio and hasattr(passeio, 'preco_base') and passeio.preco_base:
                valor_reserva = passeio.preco_base
        reserva_obj = Reserva(
            codigo_reserva=codigo_reserva,
            cliente_id=cli.id,
            passeio_id=passeio_id,
            disponibilidade_id=disponibilidade_id,
            veiculo_id=reserva.get("veiculo_id"),
            quantidade_pessoas=reserva.get("quantidade_pessoas", 1),
            preco_total=valor_reserva,
            nome_cliente=reserva.get("nome_cliente", ""),
            email_cliente=reserva.get("email_cliente", ""),
        )
        db.add(reserva_obj)
        db.commit()
        db.refresh(reserva_obj)
        link_whatsapp = None
        if "anuncio_id" in reserva:
            from app.models.anuncio import Anuncio
            anuncio = db.query(Anuncio).filter(Anuncio.id == reserva["anuncio_id"]).first()
            if anuncio:
                notif = Notificacao(
                    mensagem=f"Nova solicitação de reserva para o evento '{anuncio.titulo}' de {reserva_obj.nome_cliente} ({reserva_obj.email_cliente}).",
                    usuario_id=anuncio.guia_id,
                    lida=False,
                    criada_em=datetime.datetime.utcnow()
                )
                db.add(notif)
                db.commit()
                link_whatsapp = anuncio.link_contato
        print("[DEBUG] Reserva de passeio criada:", reserva_obj)
        return {"reserva": reserva_obj, "whatsapp": link_whatsapp}

    raise HTTPException(status_code=400, detail="Dados insuficientes para criar reserva.")

@router.get("/", response_model=List[ReservaResponse])
def listar_reservas(db: Session = Depends(get_db)):
    return db.query(Reserva).all()

@router.post("/aceitar/{id}")
def aceitar_reserva(id: int, db: Session = Depends(get_db), payload: dict | None = Body(default=None)):
    reserva = db.query(Reserva).filter(Reserva.id == id).first()
    if not reserva:
        raise HTTPException(status_code=404, detail="Reserva não encontrada.")
    # Atualiza observações com o quarto escolhido se enviado
    if payload and payload.get("quarto"):
        q = payload.get("quarto")
        extra = f" | quarto atribuído: {q}"
        reserva.observacoes = (reserva.observacoes or "") + extra
    reserva.status = StatusReserva.CONFIRMADA.value
    reserva.data_confirmacao = datetime.datetime.utcnow()
    db.commit()
    db.refresh(reserva)
    return {"message": "Reserva aceita com sucesso.", "reserva": reserva}

@router.post("/recusar/{id}")
def recusar_reserva(id: int, db: Session = Depends(get_db), payload: dict | None = Body(default=None)):
    reserva = db.query(Reserva).filter(Reserva.id == id).first()
    if not reserva:
        raise HTTPException(status_code=404, detail="Reserva não encontrada.")
    reserva.status = StatusReserva.CANCELADA.value
    db.commit()
    db.refresh(reserva)
    return {"message": "Reserva recusada com sucesso.", "reserva": reserva}
