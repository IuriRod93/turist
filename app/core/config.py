"""
Configurações da aplicação
"""

from typing import List, Optional, Any
from pydantic import AnyHttpUrl, validator, BaseModel
import os

class BaseSettings(BaseModel):
    class Config:
        env_file = ".env"
        case_sensitive = True

class Settings(BaseSettings):
    # Dados do pagador Mercado Pago
    MERCADOPAGO_PAYER_EMAIL: str = ""
    MERCADOPAGO_PAYER_FIRST_NAME: str = ""
    MERCADOPAGO_PAYER_LAST_NAME: str = ""
    MERCADOPAGO_PAYER_CPF: str = ""
    # Configurações do Mercado Pago
    MERCADOPAGO_ACCESS_TOKEN: str = os.getenv("MERCADOPAGO_ACCESS_TOKEN", "")
    MERCADOPAGO_COLLECTOR_ID: str = os.getenv("MERCADOPAGO_COLLECTOR_ID", "")
    MERCADOPAGO_POS_ID: str = os.getenv("MERCADOPAGO_POS_ID", "")
    MERCADOPAGO_PUBLIC_KEY: str = os.getenv("MERCADOPAGO_PUBLIC_KEY", "")
    MERCADOPAGO_CLIENT_ID: str = os.getenv("MERCADOPAGO_CLIENT_ID", "")
    MERCADOPAGO_CLIENT_SECRET: str = os.getenv("MERCADOPAGO_CLIENT_SECRET", "")
    
    # Configurações básicas
    PROJECT_NAME: str = "Turist - Sistema de Turismo"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "Sistema completo de gestão de passeios turísticos"
    
    # Configurações do banco de dados
    DATABASE_URL: str = "sqlite:///./turist.db"
    
    # Configurações de segurança
    SECRET_KEY: str = os.getenv("SECRET_KEY", "sua_chave_secreta_super_segura_aqui")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Configurações de CORS
    ALLOWED_ORIGINS: List[AnyHttpUrl] = [
        "http://localhost:3000",
        "http://localhost:8080",
        "http://localhost:8000",
    ]
    
    # Configurações do Banco Inter
    INTER_CLIENT_ID: str = os.getenv("INTER_CLIENT_ID", "")
    INTER_CLIENT_SECRET: str = os.getenv("INTER_CLIENT_SECRET", "")
    INTER_ACCESS_TOKEN: str = os.getenv("INTER_ACCESS_TOKEN", "")
    INTER_PIX_KEY: str = os.getenv("INTER_PIX_KEY", "")

    class Config:
        env_file = ".env"
        case_sensitive = True
    # Configurações do Stripe
    STRIPE_SECRET_KEY: str = os.getenv("STRIPE_SECRET_KEY", "")
    STRIPE_WEBHOOK_SECRET: str = os.getenv("STRIPE_WEBHOOK_SECRET", "")
    
    # Configurações do Twilio
    TWILIO_ACCOUNT_SID: str = os.getenv("TWILIO_ACCOUNT_SID", "")
    TWILIO_AUTH_TOKEN: str = os.getenv("TWILIO_AUTH_TOKEN", "")
    TWILIO_PHONE_NUMBER: str = os.getenv("TWILIO_PHONE_NUMBER", "")
    
    # Configurações do Redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")

    # Configurações do OpenAI / Modelos LLM
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    # Modelo padrão a ser usado pela aplicação. Pode ser alterado via .env
    OPENAI_DEFAULT_MODEL: str = os.getenv("OPENAI_DEFAULT_MODEL", "gpt-5-mini")
    # Ativa/Desativa o uso do GPT-5 mini para todos os clientes (controlável por .env)
    ENABLE_GPT5_MINI: bool = os.getenv("ENABLE_GPT5_MINI", "true").lower() in ("1", "true", "yes")
    
    # Configurações de upload
    UPLOAD_DIR: str = "uploads"
    MAX_FILE_SIZE: int = 5 * 1024 * 1024  # 5MB
    
    # Configurações de email
    SMTP_SERVER: str = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USERNAME: str = os.getenv("SMTP_USERNAME", "")
    SMTP_PASSWORD: str = os.getenv("SMTP_PASSWORD", "")
    
    # Ambiente
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    
    @validator("DATABASE_URL", pre=True)
    def build_database_url(cls, v: Optional[str], values: dict) -> Any:
        if isinstance(v, str):
            return v
        return v
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
