"""
Тесты API endpoints приложения Parking API.
Проверяет корректность работы всех REST API endpoints.
"""
import pytest
import json
from app.models import ClientParking, Parking


@pytest.mark.parametrize(
    "url",
    [
        "/clients",
        "/clients/1",
        "/parkings",
        "/parkings/1",
    ],
)
def test_get_methods(client, url):
    """Тестирование GET запросов к различным endpoints"""
    response = client.get(url)
    assert response.status_code == 200


def test_create_client(client):
    """Тестирование создания нового клиента"""
    data = {
        "name": "New",
        "surname": "Client",
        "credit_card": "9876543210987654",
        "car_number": "X999XX",
    }
    response = client.post("/clients", json=data)
    assert response.status_code == 201
    assert "id" in response.json


def test_create_client_validation(client):
    """Тестирование валидации данных при создании клиента"""
    data = {
        "name": "",  # Пустое имя должно завершиться ошибкой
        "surname": "Client",
    }
    response = client.post("/clients", json=data)
    assert response.status_code == 400
    assert "errors" in response.json


def test_create_parking(client):
    """Тестирование создания новой парковки"""
    data = {"address": "New Parking, 1", "count_places": 20}
    response = client.post("/parkings", json=data)
    assert response.status_code == 201
    assert "id" in response.json


@pytest.mark.parking
def test_enter_parking(client):
    """Тестирование процесса въезда на парковку"""
    data = {"client_id": 1, "parking_id": 1}
    response = client.post("/client_parkings", json=data)
    assert response.status_code == 201
    assert "id" in response.json

    parking_response = client.get("/parkings/1")
    assert parking_response.json["count_available_places"] == 9


@pytest.mark.parking
def test_exit_parking(client):
    """Тестирование процесса выезда с парковки"""
    # Сначала войдите на парковку
    enter_data = {"client_id": 1, "parking_id": 1}
    enter_response = client.post("/client_parkings", json=enter_data)
    assert enter_response.status_code == 201

    # Выход с парковки
    exit_response = client.delete("/client_parkings", json=enter_data)
    assert exit_response.status_code == 200

    # Проверка доступных мест восстановлена
    parking_response = client.get("/parkings/1")
    assert parking_response.json["count_available_places"] == 10


def test_pagination(client):
    """Тестирование пагинации в API"""
    response = client.get('/clients?page=1&per_page=1')
    assert response.status_code == 200
    assert 'total' in response.json
    assert 'pages' in response.json
    assert 'current_page' in response.json


def test_api_docs(client):
    """Тестирование доступности документации API"""
    response = client.get('/docs')
    assert response.status_code == 200

    response = client.get('/api/swagger.json')
    assert response.status_code == 200
