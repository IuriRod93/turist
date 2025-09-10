from fastapi import APIRouter, Request, Depends, Response
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import io
import pandas as pd
from app.core.database import get_db
from app.models.user import User
from app.models.passeio import Veiculo
from app.models.reserva import Reserva
from app.models.passeio import Passeio
from app.models.anuncio import Anuncio
from app.models.notificacao import Notificacao

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/hospede/relatorios")
def relatorios_completos(request: Request, db: Session = Depends(get_db)):
    # Relatório de movimentações
    reservas = db.query(Reserva).all()
    veiculos = db.query(Veiculo).all()
    passeios = db.query(Passeio).all()
    anuncios = db.query(Anuncio).all()
    notificacoes = db.query(Notificacao).all()
    # Relatório financeiro (exemplo: soma dos valores das reservas pagas)
    total_financeiro = sum([r.valor_pago or 0 for r in reservas if hasattr(r, 'valor_pago')])
    return templates.TemplateResponse("hospede/relatorios.html", {
        "request": request,
        "reservas": reservas,
        "veiculos": veiculos,
        "passeios": passeios,
        "anuncios": anuncios,
        "notificacoes": notificacoes,
        "total_financeiro": total_financeiro
    })


# Endpoint para exportação do relatório financeiro em Excel
@router.get("/hospede/relatorios/export")
def exportar_relatorio_excel(request: Request, db: Session = Depends(get_db), tipo_anuncio: str = '', status_pagamento: str = ''):
    # Filtrar reservas conforme parâmetros
    query = db.query(Reserva)
    if status_pagamento:
        query = query.filter(Reserva.status == status_pagamento)
    reservas = query.all()

    # Buscar dados detalhados de anúncio, cliente e valores
    data = []
    valor_total = 0
    for r in reservas:
        anuncio = db.query(Anuncio).filter(Anuncio.id == r.anuncio_id).first() if hasattr(r, 'anuncio_id') else None
        cliente = db.query(User).filter(User.id == r.cliente_id).first() if hasattr(r, 'cliente_id') else None
        valor_pago = r.valor_pago if hasattr(r, 'valor_pago') and r.valor_pago else 0
        valor_pendente = r.valor_pendente if hasattr(r, 'valor_pendente') and r.valor_pendente else 0
        valor_total += valor_pago
        data.append({
            'Serviço Contratado': anuncio.titulo if anuncio else '-',
            'Tipo do Serviço': anuncio.tipo if anuncio else '-',
            'Usuário': cliente.full_name if cliente and hasattr(cliente, 'full_name') else '-',
            'Data da Reserva': str(r.data_reserva) if hasattr(r, 'data_reserva') and r.data_reserva else '-',
            'Valor Recebido': valor_pago,
            'Valor Pendente': valor_pendente,
            'Status': r.status
        })

    # Criar DataFrame detalhado
    df = pd.DataFrame(data)

    # Adicionar linha de soma total ao final
    total_row = {
        'Serviço Contratado': '',
        'Tipo do Serviço': '',
        'Usuário': '',
        'Data da Reserva': 'TOTAL',
        'Valor Recebido': valor_total,
        'Valor Pendente': df['Valor Pendente'].sum() if not df.empty else 0,
        'Status': ''
    }
    df = pd.concat([df, pd.DataFrame([total_row])], ignore_index=True)

    # Gerar Excel
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Relatório Detalhado')
    output.seek(0)
    return Response(
        content=output.read(),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=relatorio_hospede_detalhado.xlsx"}
    )
