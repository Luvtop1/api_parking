"""
Конфигурация pytest для тестирования приложения.
Содержит фикстуры для создания тестового приложения, базы данных и тестовых данных.
"""
import pytest
import tempfile
import os

from app import create_app, db
from app.models import Client, Parking


@pytest.fixture(scope="function")
def app():
    """Фикстура создания приложения с тестовой конфигурацией"""
    # Создать временный файл базы данных
    db_fd, db_path = tempfile.mkstemp()

    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_path}",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
    })

    with app.app_context():
        db.create_all()

        # Create test data
        client1 = Client(
            name="John",
            surname="Doe",
            credit_card="4111111111111111",
            car_number="A123BC",
        )
        client2 = Client(name="Jane", surname="Smith", car_number="B456DE")
        db.session.add_all([client1, client2])

        parking1 = Parking(
            address="Main Street, 1",
            opened=True,
            count_places=10,
            count_available_places=10,
        )
        parking2 = Parking(
            address="Second Street, 2",
            opened=False,
            count_places=5,
            count_available_places=5,
        )
        db.session.add_all([parking1, parking2])

        db.session.commit()

        yield app

        db.session.remove()
        db.drop_all()

    os.close(db_fd)
    os.unlink(db_path)


@pytest.fixture
def client(app):
    """Фикстура тестового клиента"""
    return app.test_client()


@pytest.fixture
def db_session(app):
    """Фикстура сессии базы данных"""
    with app.app_context():
        yield db.session
        db.session.rollback()


@pytest.fixture
def new_client_data():
    """Фикстура тестовых данных для нового клиента"""
    return {
        "name": "New",
        "surname": "Client",
        "credit_card": "5555555555555555",
        "car_number": "X999XX",
    }


@pytest.fixture
def new_parking_data():
    """Фикстура тестовых данных для новой парковки"""
    return {"address": "New Parking Address", "count_places": 15, "opened": True}


def pytest_configure(config):
    """Конфигурация маркеров pytest"""
    config.addinivalue_line("markers", "parking: mark tests for parking functionality")
