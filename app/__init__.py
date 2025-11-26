from flask import Flask
from .controllers.package_controller import bp as package_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(package_bp)
    return app
