"""
Модели базы данных для системы управления парковкой.
Определяет таблицы: Клиенты, Парковки и Связь клиент-парковка.
"""
from . import db


class Client(db.Model):
    """Модель клиента парковки"""
    __tablename__ = "client"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    surname = db.Column(db.String(50), nullable=False)
    credit_card = db.Column(db.String(50))
    car_number = db.Column(db.String(10))

    parkings = db.relationship("ClientParking", backref="client", lazy=True)

    # Add indexes for frequently queried fields
    __table_args__ = (
        db.Index('idx_client_name', 'name'),
        db.Index('idx_client_car_number', 'car_number'),
    )


class Parking(db.Model):
    """Модель парковки"""
    __tablename__ = "parking"

    id = db.Column(db.Integer, primary_key=True)
    address = db.Column(db.String(100), nullable=False)
    opened = db.Column(db.Boolean)
    count_places = db.Column(db.Integer, nullable=False)
    count_available_places = db.Column(db.Integer, nullable=False)

    clients = db.relationship("ClientParking", backref="parking", lazy=True)

    # Add indexes for frequently queried fields
    __table_args__ = (
        db.Index('idx_parking_opened', 'opened'),
        db.Index('idx_parking_available', 'count_available_places'),
    )


class ClientParking(db.Model):
    """Модель связи клиента и парковки (сессии парковки)"""
    __tablename__ = "client_parking"

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey("client.id"))
    parking_id = db.Column(db.Integer, db.ForeignKey("parking.id"))
    time_in = db.Column(db.DateTime)
    time_out = db.Column(db.DateTime)

    __table_args__ = (
        db.UniqueConstraint("client_id", "parking_id", name="unique_client_parking"),
        db.Index('idx_client_parking_time', 'time_in', 'time_out'),
        db.Index('idx_active_parking', 'client_id', 'parking_id', 'time_out'),
    )
