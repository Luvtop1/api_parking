"""
Инициализация Flask приложения и настройка расширений.
Создает экземпляр приложения, настраивает базу данных, миграции и API маршруты.
"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()


def create_app(config_class=None):
    """
       Фабрика для создания Flask приложения.

       Args:
           config_class: Класс конфигурации, если None используется конфигурация по умолчанию

       Returns:
           Flask: Сконфигурированное Flask приложение
    """
    app = Flask(__name__)

    if config_class is None:
        from config import config
        app.config.from_object(config['default'])
    else:
        app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    from . import routes, models

    app.register_blueprint(routes.api)

    # Initialize API documentation
    from .docs import init_docs
    init_docs(app)

    return app
