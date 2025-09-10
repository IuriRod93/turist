from app.core.database import SessionLocal
from app.models.anuncio import Anuncio
from app.models.anuncio_quarto import AnuncioQuarto
from datetime import date

# Anúncios de Passeios/Guia (tabela Anuncio)
def popular_anuncios_guia():
    db = SessionLocal()
    anuncios = [
        Anuncio(
            titulo="Passeio Ilha do Sol",
            tipo_evento="Passeio",
            tipos=["passeio"],
            descricao="Passeio de barco para a Ilha do Sol com guia especializado.",
            local="Praia Central",
            data_evento=date(2025, 8, 30),
            preco=120.0,
            link_contato="https://wa.me/5511999999999",
            imagens=["/uploads/anuncios/passeio_ilha.jpg"],
            guia_id=1
        ),
        Anuncio(
            titulo="Viagem Cultural Serra Azul",
            tipo_evento="Viagem",
            tipos=["viagem"],
            descricao="Viagem de 2 dias para a Serra Azul com hospedagem inclusa.",
            local="Serra Azul",
            data_evento=date(2025, 9, 10),
            preco=350.0,
            link_contato="https://wa.me/5511988888888",
            imagens=["/uploads/anuncios/serra_azul.jpg"],
            guia_id=1
        ),
    ]
    for a in anuncios:
        db.add(a)
    db.commit()
    db.close()
    print("Anúncios de passeios/guia inseridos com sucesso!")

# Anúncios de Quartos e Frotista (tabela AnuncioQuarto)
def popular_anuncios_quarto_frotista():
    db = SessionLocal()
    anuncios = [
        AnuncioQuarto(
            quarto="Suíte Master",
            valor=200.0,
            descricao="Suíte com vista para o mar, ar-condicionado e Wi-Fi.",
            detalhes="Café da manhã incluso.",
            titulo="Suíte Master com Vista",
            localidade="Centro",
            nota=9.5,
            beneficios=["Wi-Fi", "Café da manhã", "Ar-condicionado"],
            link_contato="https://wa.me/5511977777777",
            imagem_principal="/uploads/anuncios/suite_master.jpg",
            imagens=["/uploads/anuncios/suite_master.jpg"],
            tipos=["hospedagem"]
        ),
        AnuncioQuarto(
            quarto="Van Executiva",
            valor=350.0,
            descricao="Van para até 15 pessoas, ideal para passeios em grupo.",
            detalhes="Seguro incluso, motorista profissional.",
            titulo="Van Executiva para Passeios",
            localidade="Rodoviária",
            nota=8.8,
            beneficios=["Ar-condicionado", "Seguro", "Motorista"],
            link_contato="https://wa.me/5511966666666",
            imagem_principal="/uploads/anuncios/van_executiva.jpg",
            imagens=["/uploads/anuncios/van_executiva.jpg"],
            tipos=["frotista"]
        ),
    ]
    for a in anuncios:
        db.add(a)
    db.commit()
    db.close()
    print("Anúncios de quartos e frotista inseridos com sucesso!")

if __name__ == "__main__":
    popular_anuncios_guia()
    popular_anuncios_quarto_frotista()
