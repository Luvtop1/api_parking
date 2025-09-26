"""
Схемы Marshmallow для валидации и сериализации данных.
Определяет структуру данных для API запросов и ответов.
"""
from marshmallow import Schema, fields, validate, validates_schema, ValidationError
from .models import Client, Parking


class ClientSchema(Schema):
    """Схема для валидации данных клиента"""
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=50))
    surname = fields.Str(required=True, validate=validate.Length(min=1, max=50))
    credit_card = fields.Str(validate=validate.Length(min=13, max=19))
    car_number = fields.Str(validate=validate.Length(min=1, max=10))

    @validates_schema
    def validate_credit_card(self, data, **kwargs):
        """Валидация номера кредитной карты"""
        if 'credit_card' in data and data['credit_card']:
            # Базовая проверка кредитной карты
            card_number = data['credit_card'].replace(' ', '')
            if not card_number.isdigit():
                raise ValidationError('Credit card must contain only digits')


class ParkingSchema(Schema):
    """Схема для валидации данных парковки"""
    id = fields.Int(dump_only=True)
    address = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    opened = fields.Bool(load_default=True)
    count_places = fields.Int(required=True, validate=validate.Range(min=1))
    count_available_places = fields.Int(dump_only=True)


class ClientParkingSchema(Schema):
    """Схема для валидации данных парковочной сессии"""
    id = fields.Int(dump_only=True)
    client_id = fields.Int(required=True)
    parking_id = fields.Int(required=True)
    time_in = fields.DateTime(dump_only=True)
    time_out = fields.DateTime(dump_only=True)


# Создать экземпляры схемы
client_schema = ClientSchema()
clients_schema = ClientSchema(many=True)
parking_schema = ParkingSchema()
parkings_schema = ParkingSchema(many=True)
client_parking_schema = ClientParkingSchema()
