import sys
import os
from flask import Flask

# Adiciona a raiz do projeto ao sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Agora os imports absolutos funcionam
from app.controllers.package_controller import bp as package_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(package_bp, url_prefix="/package")
    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
