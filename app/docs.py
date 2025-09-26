"""
Документация API с использованием Swagger/OpenAPI.
Содержит маршруты для спецификации OpenAPI и Swagger UI интерфейса.
"""
from flask import jsonify


def init_docs(app):
    """Инициализация документации API без внешних зависимостей"""

    @app.route('/api/swagger.json')
    def swagger_spec():
        """Генерация OpenAPI спецификации в формате JSON"""
        return jsonify({
            "openapi": "3.0.0",
            "info": {
                "title": "Parking API",
                "version": "1.0.0",
                "description": "API for parking management"
            },
            "paths": {
                "/clients": {
                    "get": {
                        "summary": "Get all clients",
                        "description": "Get all clients with pagination",
                        "parameters": [
                            {
                                "name": "page",
                                "in": "query",
                                "schema": {"type": "integer", "default": 1}
                            },
                            {
                                "name": "per_page",
                                "in": "query",
                                "schema": {"type": "integer", "default": 10}
                            }
                        ],
                        "responses": {
                            "200": {"description": "List of clients"}
                        }
                    },
                    "post": {
                        "summary": "Create new client",
                        "requestBody": {
                            "content": {
                                "application/json": {
                                    "schema": {
                                        "type": "object",
                                        "properties": {
                                            "name": {"type": "string"},
                                            "surname": {"type": "string"},
                                            "credit_card": {"type": "string"},
                                            "car_number": {"type": "string"}
                                        }
                                    }
                                }
                            }
                        },
                        "responses": {
                            "201": {"description": "Client created"},
                            "400": {"description": "Validation error"}
                        }
                    }
                },
                "/clients/{client_id}": {
                    "get": {
                        "summary": "Get client by ID",
                        "parameters": [
                            {
                                "name": "client_id",
                                "in": "path",
                                "required": True,
                                "schema": {"type": "integer"}
                            }
                        ],
                        "responses": {
                            "200": {"description": "Client details"},
                            "404": {"description": "Client not found"}
                        }
                    }
                },
                "/parkings": {
                    "get": {
                        "summary": "Get all parkings",
                        "responses": {
                            "200": {"description": "List of parkings"}
                        }
                    },
                    "post": {
                        "summary": "Create new parking",
                        "responses": {
                            "201": {"description": "Parking created"},
                            "400": {"description": "Validation error"}
                        }
                    }
                },
                "/parkings/{parking_id}": {
                    "get": {
                        "summary": "Get parking by ID",
                        "responses": {
                            "200": {"description": "Parking details"},
                            "404": {"description": "Parking not found"}
                        }
                    }
                },
                "/client_parkings": {
                    "post": {
                        "summary": "Enter parking",
                        "responses": {
                            "201": {"description": "Entered successfully"},
                            "400": {"description": "Parking unavailable"},
                            "404": {"description": "Not found"}
                        }
                    },
                    "delete": {
                        "summary": "Exit parking",
                        "responses": {
                            "200": {"description": "Exited successfully"},
                            "400": {"description": "No credit card"},
                            "404": {"description": "Active record not found"}
                        }
                    }
                },
                "/client_parkings/active": {
                    "get": {
                        "summary": "Get active parkings",
                        "responses": {
                            "200": {"description": "List of active sessions"}
                        }
                    }
                }
            }
        })

    @app.route('/docs')
    def swagger_ui():
        """Отображение Swagger UI интерфейса для тестирования API"""
        return '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Parking API Documentation</title>
            <link rel="stylesheet" type="text/css" href="https://unpkg.com/swagger-ui-dist@3/swagger-ui.css">
        </head>
        <body>
            <div id="swagger-ui"></div>
            <script src="https://unpkg.com/swagger-ui-dist@3/swagger-ui-bundle.js"></script>
            <script>
                SwaggerUIBundle({
                    url: '/api/swagger.json',
                    dom_id: '#swagger-ui',
                });
            </script>
        </body>
        </html>
        '''
