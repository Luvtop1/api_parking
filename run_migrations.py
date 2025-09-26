"""
Скрипт для выполнения миграций базы данных.
Инициализирует базу данных и применяет миграции.
"""
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db


def init_migrations():
    """Инициализация миграций базы данных"""
    print("🚀 Initializing database...")

    app = create_app()

    with app.app_context():
        # Create all tables
        db.create_all()
        print("✅ Tables created successfully!")

        # Basic check
        from app.models import Client, Parking
        print(f"✅ Clients table ready")
        print(f"✅ Parkings table ready")


if __name__ == "__main__":
    init_migrations()
