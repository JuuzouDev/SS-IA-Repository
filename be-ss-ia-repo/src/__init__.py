import os
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from .models import db #instancia de la DB desde Models
from .config import config_options #importacion de clase de Desarrollo

#Creacion de instancia JWT
jwt = JWTManager()

#Configuracion de CORS Para ambos entornos

def _parse_cors_origins(config_class):
    raw_origins = os.getenv('CORS_ORIGINS', '').strip()
    if raw_origins:
        origins = [o.strip() for o in raw_origins.split('') if o.strip()]
        return origins[0] if len(origins) == 1 else origins

    if getattr(config_class, 'DEBUG', False):
        return ['http://localhost:8080', 'http://127.0.0.1:8080']

    return[]

#Creacion de APP
def create_app(config_name = None):
    app = Flask(__name__)

    #Carga de las Configuraciones completa
    env_name = (
        config_name
        or os.getenv('FLASK_ENV')
        or os.getenv('APP_ENV')
        or 'default'
    ).lower()
    config_class = config_options.get(env_name, config_options['default'])

    #Carga y configuracion de carpeta de reportes PDF
    app.config.from_object(config_class)
    config_class.init_app(app)

    #Inicializacion de Extenciones
    jwt.init_app(app)
    db.init_app(app)

    #configuracion de CORS por entorno
    cors_origins = _parse_cors_origins(config_class)
    CORS(
        app,
        resources={
            r"/*":{
                "origins": cors_origins,
                "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
                "allow_headers":  ["Content-Type", "Authorization"],
            }
        },
        supports_credentials= True
    )

    ##########################
    # Administracion de BP's #
    ##########################
    
    #importacion
    from .routes.main import main_bp
    from .routes.auth import auth_bp
    from .routes.projects import projects_bp
    from .routes.assistant import assistant_bp
    
    #registro
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(projects_bp, url_prefix='/projects')
    app.register_blueprint(assistant_bp, url_prefix = '/assistant')


    return app
