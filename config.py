import os
from datetime import timedelta

class Config:
    """Configurações padrão da aplicação"""
    
    # Chave secreta
    SECRET_KEY = os.environ.get("SECRET_KEY") or "clinica-secreta-dev"
    
    # Configuração do banco de dados MySQL (prioriza DATABASE_URL do Railway)
    DATABASE_URL = os.environ.get("DATABASE_URL")
    if DATABASE_URL:
        SQLALCHEMY_DATABASE_URI = DATABASE_URL.replace("mysql://", "mysql+pymysql://")
    else:
        MYSQL_HOST = os.environ.get("MYSQL_HOST") or "localhost"
        MYSQL_USER = os.environ.get("MYSQL_USER") or "root"
        MYSQL_PASSWORD = os.environ.get("MYSQL_PASSWORD") or "password"
        MYSQL_DB = os.environ.get("MYSQL_DB") or "clinica_db"
        MYSQL_PORT = os.environ.get("MYSQL_PORT") or 3306
        SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configurações de sessão
    PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
    SESSION_COOKIE_SECURE = False  # Mude para True em produção com HTTPS
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"


class DevelopmentConfig(Config):
    """Configurações para desenvolvimento"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Configurações para produção"""
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True  # Requer HTTPS


class TestingConfig(Config):
    """Configurações para testes"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


# Seleção de configuração baseada em variável de ambiente
config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
    "default": DevelopmentConfig
}
