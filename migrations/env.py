"""
Конфигурация Alembic для миграций базы данных.
Настраивает окружение для выполнения миграций в онлайн и офлайн режимах.
"""
from __future__ import with_statement

import logging
from logging.config import fileConfig

from flask import current_app

from alembic import context

# это объект Alembic Config, который предоставляет
# доступ к значениям в используемом файле .ini.
config = context.config

# Интерпретировать файл конфигурации для ведения журнала Python.
fileConfig(config.config_file_name)
logger = logging.getLogger('alembic.env')


def get_engine():
    try:
        # это работает с Flask-SQLAlchemy<3 и Alchemica
        return current_app.extensions['migrate'].db.get_engine()
    except TypeError:
        # это работает с Flask-SQLAlchemy>=3
        return current_app.extensions['migrate'].db.engine


def get_engine_url():
    try:
        return get_engine().url.render_as_string(hide_password=False).replace(
            '%', '%%')
    except AttributeError:
        return str(get_engine().url).replace('%', '%%')


# добавьте сюда объект MetaData вашей модели
# для поддержки «автоматической генерации»
from app.models import db

target_metadata = db.metadata


def run_migrations_offline():
    """Выполнение миграций в офлайн режиме"""
    url = get_engine_url()
    context.configure(
        url=url, target_metadata=target_metadata, literal_binds=True
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Выполнение миграций в онлайн режиме"""

    def process_revision_directives(context, revision, directives):
        if getattr(config.cmd_opts, 'autogenerate', False):
            script = directives[0]
            if script.upgrade_ops.is_empty():
                directives[:] = []
                logger.info('No changes in schema detected.')

    connectable = get_engine()

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            process_revision_directives=process_revision_directives,
            **current_app.extensions['migrate'].configure_args
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
