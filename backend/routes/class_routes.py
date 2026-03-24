from flask import Blueprint, request, jsonify
from services import class_service

bp = Blueprint("classes", __name__, url_prefix="/api/classes")


@bp.route("/", methods=["GET"])
def list_classes():
    program_id = request.args.get("program_id", type=int)
    if program_id:
        classes = class_service.get_classes_by_program(program_id)
    else:
        classes = class_service.get_all_classes()
    return jsonify([c.to_dict() for c in classes]), 200


@bp.route("/<int:class_id>", methods=["GET"])
def get_class(class_id):
    class_ = class_service.get_class_by_id(class_id)
    if not class_:
        return jsonify({"error": "Class not found"}), 404
    return jsonify(class_.to_dict()), 200


@bp.route("/", methods=["POST"])
def create_class():
    data = request.get_json()
    if not data or not data.get("name") or not data.get("program_id"):
        return jsonify({"error": "name and program_id are required"}), 400
    class_ = class_service.create_class(data)
    return jsonify(class_.to_dict()), 201


@bp.route("/<int:class_id>", methods=["PUT"])
def update_class(class_id):
    data = request.get_json()
    class_ = class_service.update_class(class_id, data)
    if not class_:
        return jsonify({"error": "Class not found"}), 404
    return jsonify(class_.to_dict()), 200


@bp.route("/<int:class_id>", methods=["DELETE"])
def delete_class(class_id):
    success = class_service.delete_class(class_id)
    if not success:
        return jsonify({"error": "Class not found"}), 404
    return jsonify({"message": "Class deleted"}), 200
