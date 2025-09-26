"""
Конфигурация Flask приложения для различных окружений.
Содержит настройки для разработки, тестирования и продакшена.
"""
import os


class Config:
    """Базовая конфигурация приложения"""
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.environ.get('SECRET_KEY') or os.urandom(24)  # Безопаснее


class DevelopmentConfig(Config):
    """Конфигурация для окружения разработки"""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get('DEV_DATABASE_URL') or \
                              'sqlite:///parking_dev.db'


class TestingConfig(Config):
    """Конфигурация для тестового окружения"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = os.environ.get('TEST_DATABASE_URL') or \
                              'sqlite:///:memory:'


class ProductionConfig(Config):
    """Конфигурация для продакшн окружения"""
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
                              'sqlite:///parking_prod.db'


config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
