import os
from dotenv import load_dotenv

load_dotenv()


def _parse_bool(value, default=False):
    if value is None:
        return default
    return str(value).strip().lower() in ('1', 'true', 'yes', 'on')


class Config:
    """Configuración base"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-key-7944-fesc')
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', SECRET_KEY)
    JWT_ACCESS_TOKEN_EXPIRES = 3600 * 24  # 24 horas

    # Base de datos
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_pre_ping': True,
        'pool_recycle': 1800,
        'pool_size': 5,
        'max_overflow': 10,
    }

    # Carpeta de reportes PDF
    UPLOAD_FOLDER = os.path.join(
        os.path.abspath(os.path.dirname(__file__)),
        'static',
        'uploads',
        'reports',
    )
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    # Orígenes CORS (opcional, útil si quieres leerlo desde app.config)
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '')

    @classmethod
    def init_app(cls, app):
        os.makedirs(cls.UPLOAD_FOLDER, exist_ok=True)


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    REMEMBER_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SECURE = _parse_bool(os.getenv('COOKIE_SECURE'), default=True)

    @classmethod
    def init_app(cls, app):
        super().init_app(app)

        missing = []
        if not app.config.get('SQLALCHEMY_DATABASE_URI'):
            missing.append('DATABASE_URL')

        secret = app.config.get('SECRET_KEY')
        if not secret or secret == 'dev-key-7944-fesc':
            missing.append('SECRET_KEY')

        jwt_secret = app.config.get('JWT_SECRET_KEY')
        if not jwt_secret or jwt_secret == 'dev-key-7944-fesc':
            missing.append('JWT_SECRET_KEY')

        if missing:
            raise RuntimeError(
                f"Faltan variables críticas en .env para producción: {', '.join(missing)}"
            )


config_options = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig,
}
