#!/usr/bin/env python3
"""
Точка входа приложения Parking API.
Инициализирует базу данных и запускает Flask приложение.
"""
import os
import sys

# Добавляем путь к проекту
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import Client, Parking, ClientParking


def init_database():
    """Инициализация базы данных с тестовыми данными"""
    app = create_app()

    with app.app_context():
        # Создаем все таблицы
        db.create_all()

        # Проверяем, есть ли уже данные
        if Client.query.count() == 0:
            # Создаем тестовые данные
            client1 = Client(
                name="Иван",
                surname="Петров",
                credit_card="4111111111111111",
                car_number="А123БВ"
            )
            client2 = Client(
                name="Мария",
                surname="Сидорова",
                car_number="В456ГД"
            )
            db.session.add_all([client1, client2])

            parking1 = Parking(
                address="ул. Центральная, 1",
                opened=True,
                count_places=20,
                count_available_places=20
            )
            parking2 = Parking(
                address="пр. Ленина, 10",
                opened=True,
                count_places=15,
                count_available_places=15
            )
            db.session.add_all([parking1, parking2])

            db.session.commit()
            print("✅ Тестовые данные добавлены!")

        print("✅ База данных готова!")
        print(f"   Клиентов: {Client.query.count()}")
        print(f"   Парковок: {Parking.query.count()}")


if __name__ == "__main__":
    init_database()
