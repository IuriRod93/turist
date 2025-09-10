from app.core.database import SessionLocal
from app.models.user import User, Hotel
from sqlalchemy.exc import IntegrityError
from datetime import datetime

def popular_tabelas():
    db = SessionLocal()
    try:
        # Usuário de teste
        user = User(
            id=1,
            email='teste@teste.com',
            username='teste',
            full_name='Usuário Teste',
            hashed_password='senha_hash',
            user_type='hospede',
            is_active=True,
            is_verified=False,
            created_at=datetime.now()
        )
        db.merge(user)

        # Hotel de teste
        hotel = Hotel(
            id=1,
            nome='Hotel Teste',
            endereco='Rua Teste, 123',
            telefone='11999999999',
            email='hotel@teste.com',
            cnpj='12345678000199',
            desconto_percentual=0,
            is_active=True,
            created_at=datetime.now()
        )
        db.merge(hotel)

        db.commit()
        print('Usuário e hotel de teste inseridos com sucesso!')
    except IntegrityError as e:
        db.rollback()
        print('Erro de integridade:', e)
    finally:
        db.close()

if __name__ == "__main__":
    popular_tabelas()
