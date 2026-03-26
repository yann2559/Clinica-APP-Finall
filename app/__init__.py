import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import pymysql

# Ativa o suporte ao MySQL
pymysql.install_as_MySQLdb()

# Objetos globais
db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    
    # Carregar configurações do arquivo config.py
    from config import config as app_config
    config_name = os.environ.get('FLASK_ENV') or 'default'
    app.config.from_object(app_config[config_name])

    # Inicializa as extensões
    db.init_app(app)
    login_manager.init_app(app)
    
    # Configuração de login
    login_manager.login_view = 'main.login'
    login_manager.login_message = "Por favor, faça login para acessar esta página."
    login_manager.login_message_category = "info"

    with app.app_context():
        # Importa as rotas e modelos
        from . import routes, models
        
        # Registro dos Blueprints
        app.register_blueprint(routes.main_bp)
        app.register_blueprint(routes.pacientes_bp)
        app.register_blueprint(routes.profissionais_bp)
        app.register_blueprint(routes.consultas_bp)
        app.register_blueprint(routes.agendamentos_bp)
        app.register_blueprint(routes.acessos_bp)
        
        # Loader de usuário para o Flask-Login funcionar
        @login_manager.user_loader
        def load_user(user_id):
            from .models import Usuario
            return Usuario.query.get(int(user_id))
            
    return app
