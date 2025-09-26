#!/usr/bin/env python3
"""
Утилита управления Flask приложением.
Предоставляет команды для инициализации БД, запуска сервера и работы с миграциями.
"""
import os
import sys
from app import create_app, db
from app.models import Client, Parking, ClientParking
from flask_migrate import Migrate, upgrade, migrate, init, stamp

app = create_app()
migrate = Migrate(app, db)


@app.shell_context_processor
def make_shell_context():
    """Контекст для Flask shell"""
    return {
        'db': db,
        'Client': Client,
        'Parking': Parking,
        'ClientParking': ClientParking,
        'app': app
    }


def init_db():
    """Инициализация базы данных"""
    with app.app_context():
        db.create_all()
        print("Database tables created!")


if __name__ == '__main__':
    if len(sys.argv) > 1:
        if sys.argv[1] == 'init_db':
            init_db()
        elif sys.argv[1] == 'runserver':
            app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        app.run(debug=True)
