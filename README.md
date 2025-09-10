# Turist - Sistema de Gestão de Turismo

## 🚀 Sistema Completo de Gestão de Passeios Turísticos

### 📋 Descrição
Sistema de turismo completo desenvolvido em FastAPI, focado na organização, gestão e comercialização de passeios turísticos para diferentes perfis de usuários.

### 🎯 Funcionalidades Principais

- **5 tipos de usuários**: Hóspedes, Guias/Agências, Clientes Comuns, Frotistas, Administradores
- **Gestão de passeios**: Criação, edição e gerenciamento de passeios turísticos
- **Sistema de reservas**: Reservas online com controle de disponibilidade
- **Pagamentos integrados**: Integração com Stripe para pagamentos online
- **Notificações automáticas**: WhatsApp, email e push notifications
- **Relatórios e analytics**: Painéis personalizados por tipo de usuário
- **Geolocalização**: Rastreamento de veículos e localização de passeios

### 🏗️ Arquitetura

```
turist/
├── app/
│   ├── api/
│   │   ├── v1/
│   │   │   ├── endpoints/
│   │   │   ├── dependencies/
│   │   └── auth/
│   ├── core/
│   ├── models/
│   ├── schemas/
## ⚡ Instalação

```powershell
pip install -r requirements.txt
```

## ▶️ Execução

```powershell
uvicorn main:app --reload
```

## 🌐 Exemplos de Endpoints

- Listar reservas: `GET /api/reservas`
- Criar reserva: `POST /api/reservar`
│   ├── services/
│   └── utils/
├── migrations/
├── static/
├── templates/
├── uploads/
├── requirements.txt
├── docker-compose.yml
└── Dockerfile
```

### 🚀 Instalação e Configuração

#### Pré-requisitos
- Python 3.11+
- PostgreSQL 15+
- Redis
- Docker (opcional)

#### Instalação Local

1. **Clone o repositório**
```bash
git clone [url-do-repositorio]
cd turist
```

2. **Crie o ambiente virtual**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Configure as variáveis de ambiente**
```bash
cp .env.example .env
# Edite o arquivo .env com suas configurações
```


5. **Configure o banco de dados**
```bash
# Com SQLite não é necessário criar o banco manualmente.
# Basta rodar as migrações:
alembic upgrade head
```

6. **Inicie a aplicação**
```bash
uvicorn main:app --reload
```

#### Instalação com Docker

```bash
# Construir e iniciar todos os serviços
docker-compose up --build

# Acessar a aplicação
http://localhost:8000
```

### 📊 Endpoints da API

#### Autenticação
- `POST /api/v1/auth/login` - Login de usuário
- `POST /api/v1/auth/register` - Registro de novo usuário
- `POST /api/v1/auth/refresh` - Refresh token

#### Usuários
- `GET /api/v1/users/me` - Perfil do usuário
- `PUT /api/v1/users/me` - Atualizar perfil
- `GET /api/v1/users/{id}` - Perfil de outro usuário

#### Passeios
- `GET /api/v1/passeios` - Listar passeios
- `POST /api/v1/passeios` - Criar passeio (guias/agências)
- `GET /api/v1/passeios/{id}` - Detalhes do passeio
- `PUT /api/v1/passeios/{id}` - Atualizar passeio
- `DELETE /api/v1/passeios/{id}` - Deletar passeio

#### Reservas
- `GET /api/v1/reservas` - Listar reservas do usuário
- `POST /api/v1/reservas` - Criar reserva
- `GET /api/v1/reservas/{id}` - Detalhes da reserva
- `PUT /api/v1/reservas/{id}` - Atualizar reserva
- `DELETE /api/v1/reservas/{id}` - Cancelar reserva

### 🔧 Configuração de Ambiente

#### Variáveis de Ambiente (.env)
```bash
# Banco de Dados
DATABASE_URL=sqlite:///./turist.db

# Segurança
SECRET_KEY=sua_chave_secreta_super_segura_aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Stripe (Pagamentos)
STRIPE_SECRET_KEY=sk_test_sua_chave_stripe
STRIPE_WEBHOOK_SECRET=whsec_sua_chave_webhook

# Twilio (SMS/WhatsApp)
TWILIO_ACCOUNT_SID=sua_account_sid
TWILIO_AUTH_TOKEN=seu_auth_token
TWILIO_PHONE_NUMBER=seu_numero_twilio

# Redis
REDIS_URL=redis://localhost:6379
```

### 🧪 Testes

```bash
# Executar testes
pytest

# Executar testes com cobertura
pytest --cov=app tests/
```

### 📈 Desenvolvimento

#### Planejamento de Desenvolvimento (6 semanas)

**Semana 1**: Planejamento e modelagem de dados
**Semana 2**: Backend inicial e autenticação
**Semana 3**: Pagamentos e comissões
**Semana 4**: Frontend e painéis
**Semana 5**: Ajustes finais e testes
**Semana 6**: Implantação e treinamento

### 📞 Suporte

Para suporte ou dúvidas, entre em contato através do email: suporte@turist.com.br

### 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.
