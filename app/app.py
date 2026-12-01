"""HTTP-приложение для проверки CI-ковейера."""

from flask import Flask, jsonify

def create_app():
    """Создает и настраивает экземпляр приложения."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Возвращает результат простой проверки жизнеспособности"""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Возвращает сведения о службе"""
        return jsonify(
                service="devops-ci-app",
                version="1.1.0-aleksandrov",
                status="running",
            )

    return application


app = create_app()
#
