"""
API маршруты для системы управления парковкой.
Содержит endpoints для работы с клиентами, парковками и парковочными сессиями.
"""
from datetime import datetime
from flask import Blueprint, jsonify, request
from .models import Client, ClientParking, Parking, db
from .schemas import client_schema, clients_schema, parking_schema, client_parking_schema, parkings_schema

api = Blueprint("api", __name__)


@api.route("/clients", methods=["GET"])
def get_clients():
    """Получить всех клиентов с пагинацией"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    clients = Client.query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    return jsonify({
        'clients': clients_schema.dump(clients.items),
        'total': clients.total,
        'pages': clients.pages,
        'current_page': clients.page
    })


@api.route("/clients/<int:client_id>", methods=["GET"])
def get_client(client_id):
    """Получить клиента по ID"""
    client = Client.query.get_or_404(client_id)
    return jsonify(client_schema.dump(client))


@api.route("/clients", methods=["POST"])
def create_client():
    """Создать нового клиента"""
    data = request.get_json()

    # Validate input data
    errors = client_schema.validate(data)
    if errors:
        return jsonify({"errors": errors}), 400

    client = Client(
        name=data["name"],
        surname=data["surname"],
        credit_card=data.get("credit_card"),
        car_number=data.get("car_number"),
    )

    try:
        db.session.add(client)
        db.session.commit()
        return jsonify(client_schema.dump(client)), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400


@api.route("/parkings", methods=["GET"])
def get_parkings():
    """Получить все парковки с пагинацией"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    parkings = Parking.query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    return jsonify({
        'parkings': parkings_schema.dump(parkings.items),
        'total': parkings.total,
        'pages': parkings.pages,
        'current_page': parkings.page
    })


@api.route("/parkings", methods=["POST"])
def create_parking():
    """Создать новую парковку"""
    data = request.get_json()

    # Validate input data
    errors = parking_schema.validate(data)
    if errors:
        return jsonify({"errors": errors}), 400

    parking = Parking(
        address=data["address"],
        opened=data.get("opened", True),
        count_places=data["count_places"],
        count_available_places=data["count_places"],
    )

    try:
        db.session.add(parking)
        db.session.commit()
        return jsonify(parking_schema.dump(parking)), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400


@api.route("/parkings/<int:parking_id>", methods=["GET"])
def get_parking(parking_id):
    """Получить парковку по ID"""
    parking = Parking.query.get_or_404(parking_id)
    return jsonify(parking_schema.dump(parking))


@api.route("/client_parkings", methods=["POST"])
def enter_parking():
    """Въезд на парковку"""
    data = request.get_json()

    # Validate input data
    errors = client_parking_schema.validate(data)
    if errors:
        return jsonify({"errors": errors}), 400

    client_id = data.get("client_id")
    parking_id = data.get("parking_id")

    client = Client.query.get(client_id)
    parking = Parking.query.get(parking_id)

    if not client:
        return jsonify({"error": "Client not found"}), 404
    if not parking:
        return jsonify({"error": "Parking not found"}), 404

    if not parking.opened:
        return jsonify({"error": "Parking is closed"}), 400

    if parking.count_available_places <= 0:
        return jsonify({"error": "No available places"}), 400

    # Check if client is already on parking
    existing = ClientParking.query.filter_by(
        client_id=client_id, parking_id=parking_id, time_out=None
    ).first()

    if existing:
        return jsonify({"error": "Client already on parking"}), 400

    try:
        client_parking = ClientParking(
            client_id=client_id, parking_id=parking_id, time_in=datetime.now()
        )

        parking.count_available_places -= 1
        db.session.add(client_parking)
        db.session.commit()

        return jsonify({"id": client_parking.id, "time_in": client_parking.time_in.isoformat()}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400


@api.route("/client_parkings", methods=["DELETE"])
def exit_parking():
    """Выезд с парковки"""
    data = request.get_json()

    # Validate input data
    errors = client_parking_schema.validate(data)
    if errors:
        return jsonify({"errors": errors}), 400

    client_id = data.get("client_id")
    parking_id = data.get("parking_id")

    try:
        client_parking = ClientParking.query.filter_by(
            client_id=client_id, parking_id=parking_id, time_out=None
        ).first()

        if not client_parking:
            return jsonify({"error": "No active parking record found"}), 404

        client = client_parking.client
        if not client.credit_card:
            return jsonify({"error": "No credit card for payment"}), 400

        parking = client_parking.parking
        client_parking.time_out = datetime.now()

        if parking.count_available_places < parking.count_places:
            parking.count_available_places += 1

        db.session.commit()

        return jsonify({
            "message": "Successfully exited",
            "time_in": client_parking.time_in.isoformat(),
            "time_out": client_parking.time_out.isoformat()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400


@api.route("/client_parkings/active", methods=["GET"])
def get_active_parkings():
    """Получить активные парковочные сессии"""
    active_sessions = ClientParking.query.filter_by(time_out=None).all()

    result = []
    for session in active_sessions:
        result.append({
            'id': session.id,
            'client_id': session.client_id,
            'parking_id': session.parking_id,
            'time_in': session.time_in.isoformat(),
            'client_name': f"{session.client.name} {session.client.surname}",
            'parking_address': session.parking.address
        })

    return jsonify(result)
