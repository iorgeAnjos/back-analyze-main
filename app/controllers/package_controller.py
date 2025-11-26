from flask import Blueprint, request, jsonify
from app.service.package_service import enqueue_dependencies, process_queue_items, get_result

bp = Blueprint("package", __name__)

# Fila de dependências
queue = []

@bp.route("/enqueue", methods=["POST"])
def enqueue():
    try:
        data = request.json
        enqueue_dependencies(queue, data)
        return jsonify({"message": "Dependencies added to queue", "queue_length": len(queue)}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route("/process", methods=["POST"])
def process():
    try:
        results = process_queue_items(queue)
        return jsonify({"message": "Queue processed", "results": results}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route("/result", methods=["GET"])
def result():
    try:
        return jsonify(get_result(queue)), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500