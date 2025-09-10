from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.notificacao import Notificacao
from app.models.user import User
from app.models.reserva import Reserva
from typing import List
from datetime import datetime
import re

router = APIRouter()

@router.get("/cliente", response_model=List[dict])
def listar_notificacoes_cliente(db: Session = Depends(get_db)):
    # Busca o primeiro hóspede (mock para dashboard de cliente)
    hospede = db.query(User).filter(User.user_type == "hospede").first()
    if not hospede:
        return []
    notifs = db.query(Notificacao).filter(Notificacao.usuario_id == hospede.id).order_by(Notificacao.criada_em.desc()).all()
    resultado = []
    for n in notifs:
        resultado.append({
            "id": n.id,
            "titulo": "Reserva" if "reserva" in (n.mensagem or '').lower() else "Notificação",
            "mensagem": n.mensagem,
            "lida": n.lida,
            "data": n.criada_em.isoformat() if n.criada_em else None
        })
    return resultado

@router.get("/", response_model=List[dict])
def listar_notificacoes(user_id: int = None, db: Session = Depends(get_db)):
    # Se user_id não for passado, pega todos os hospedes
    if user_id:
        notifs = db.query(Notificacao).filter(Notificacao.usuario_id == user_id).order_by(Notificacao.criada_em.desc()).all()
    else:
        # Pega todos os hóspedes
        hospedes = db.query(User).filter(User.user_type == "hospede").all()
        if not hospedes:
            return []
        
        # Se houver vários hóspedes, use o primeiro para simplicidade
        hospede = hospedes[0]
        notifs = db.query(Notificacao).filter(Notificacao.usuario_id == hospede.id).order_by(Notificacao.criada_em.desc()).all()
    
    # Log para debug
    print(f"[DEBUG] Recuperadas {len(notifs)} notificações")
    
    resultado = []
    for n in notifs:
        # Tenta encontrar a reserva associada pela mensagem
        reserva = None
        status = None
        reserva_info = {}
        
        # Busca padrões diversos para extrair informações da reserva
        reserva_patterns = [
            r"Nova solicitação de reserva para ['\"]?([^'\"]+)['\"]? de ([^ ]+)",
            r"solicitação de reserva para ['\"]?([^'\"]+)['\"]?",
            r"quarto ([^ ]+).+de (\d{4}-\d{2}-\d{2}) a (\d{4}-\d{2}-\d{2})",
            r"reserva para ['\"]?([^'\"]+)['\"]?",
            r"reserva.*código[:\s]+([A-Z0-9]+)",
            r"código[:\s]+([A-Z0-9]+)"
        ]
        
        # Tenta encontrar o padrão na mensagem
        for pattern in reserva_patterns:
            match = re.search(pattern, n.mensagem or "", re.IGNORECASE)
            if match:
                # Usar diferentes estratégias dependendo do padrão encontrado
                if pattern.startswith("Nova solicitação"):
                    quarto = match.group(1)
                    nome_cliente = match.group(2)
                    reserva_info["quarto"] = quarto
                    reserva_info["nome_cliente"] = nome_cliente
                    # Buscar reservas recentes com esse quarto e cliente
                    try:
                        # Tentamos usar os campos que podem existir no modelo
                        filtros = []
                        if hasattr(Reserva, 'observacoes'):
                            filtros.append(Reserva.observacoes.ilike(f"%{quarto}%"))
                        if hasattr(Reserva, 'codigo_reserva'):
                            filtros.append(Reserva.codigo_reserva.ilike(f"%{quarto}%"))
                        
                        if filtros:
                            reservas = db.query(Reserva).filter(*filtros).order_by(Reserva.id.desc()).limit(5).all()
                            if reservas:
                                reserva = reservas[0]
                                status = reserva.status
                    except Exception as e:
                        print(f"Erro ao buscar reserva: {e}")
                
                elif "código" in pattern:
                    codigo = match.group(1)
                    reserva_info["codigo"] = codigo
                    try:
                        if hasattr(Reserva, 'codigo_reserva'):
                            reservas = db.query(Reserva).filter(
                                Reserva.codigo_reserva == codigo
                            ).order_by(Reserva.id.desc()).all()
                            
                            if reservas:
                                reserva = reservas[0]
                                status = reserva.status
                    except Exception as e:
                        print(f"Erro ao buscar por código: {e}")
                
                else:
                    # Para outros padrões, tente extrair informações básicas
                    quarto = match.group(1)
                    reserva_info["quarto"] = quarto
                    try:
                        # Tentamos usar os campos que podem existir no modelo
                        filtros = []
                        if hasattr(Reserva, 'observacoes'):
                            filtros.append(Reserva.observacoes.ilike(f"%{quarto}%"))
                        if hasattr(Reserva, 'codigo_reserva'):
                            filtros.append(Reserva.codigo_reserva.ilike(f"%{quarto}%"))
                        
                        if filtros:
                            reservas = db.query(Reserva).filter(*filtros).order_by(Reserva.id.desc()).limit(5).all()
                            if reservas:
                                reserva = reservas[0]
                                status = reserva.status
                    except Exception as e:
                        print(f"Erro ao buscar reserva por quarto: {e}")
                
                # Se encontrou uma reserva, não precisa testar mais padrões
                if reserva:
                    break
        
        # Se ainda não encontrou, tente buscar a reserva mais recente
        if not reserva:
            try:
                # Usamos data_reserva em vez de created_at que parece não existir
                reservas = db.query(Reserva).order_by(Reserva.data_reserva.desc()).limit(5).all()
                if reservas:
                    # Verifica se alguma reserva foi criada próxima à notificação (janela de 5 minutos)
                    for r in reservas:
                        if n.criada_em and r.data_reserva and abs((n.criada_em - r.data_reserva).total_seconds()) < 300:
                            reserva = r
                            status = r.status
                            break
            except Exception as e:
                print(f"Erro ao buscar reservas recentes: {e}")
        
        # Constrói objeto de resultado com informações da notificação
        notif_obj = {
            "id": n.id,
            "mensagem": n.mensagem,
            "lida": n.lida,
            "criada_em": n.criada_em.isoformat() if n.criada_em else None,
            "reserva_id": reserva.id if reserva else None,
            "status": status if status else "pendente"  # Assume pendente como padrão se não houver status
        }
        
        # Adiciona informações da reserva se disponível
        if reserva:
            # Adiciona todos os campos disponíveis da reserva com segurança
            for attr in ['codigo_reserva', 'cliente_id', 'passeio_id', 'quantidade_pessoas', 
                         'preco_total', 'observacoes']:
                if hasattr(reserva, attr):
                    notif_obj[attr] = getattr(reserva, attr)
            
            # Campos que precisam de tratamento especial
            if hasattr(reserva, 'check_in') and reserva.check_in:
                notif_obj["check_in"] = reserva.check_in.isoformat()
            
            if hasattr(reserva, 'check_out') and reserva.check_out:
                notif_obj["check_out"] = reserva.check_out.isoformat()
            
            # Se tiver cliente_id, busca informações do cliente
            if hasattr(reserva, 'cliente_id') and reserva.cliente_id:
                cliente = db.query(User).filter(User.id == reserva.cliente_id).first()
                if cliente:
                    notif_obj["nome_cliente"] = cliente.full_name
                    notif_obj["email_cliente"] = cliente.email
        
        # Adicionamos os dados extras para exibição
        notif_obj.update(reserva_info)
        
        # Adiciona o objeto completo ao resultado
        resultado.append(notif_obj)
    
    return resultado

@router.post("/ler/{id}")
def marcar_como_lida(id: int, db: Session = Depends(get_db)):
    notif = db.query(Notificacao).filter(Notificacao.id == id).first()
    if notif:
        notif.lida = True
        db.commit()
    return {"ok": True}
