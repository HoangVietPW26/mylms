from flask import Blueprint, request, jsonify
from services import program_service

bp = Blueprint("programs", __name__, url_prefix="/api/programs")


@bp.route("/", methods=["GET"])
def list_programs():
    programs = program_service.get_all_programs()
    return jsonify([p.to_dict() for p in programs]), 200


@bp.route("/<int:program_id>", methods=["GET"])
def get_program(program_id):
    program = program_service.get_program_by_id(program_id)
    if not program:
        return jsonify({"error": "Program not found"}), 404
    return jsonify(program.to_dict()), 200


@bp.route("/", methods=["POST"])
def create_program():
    data = request.get_json()
    if not data or not data.get("name"):
        return jsonify({"error": "name is required"}), 400
    program = program_service.create_program(data)
    return jsonify(program.to_dict()), 201


@bp.route("/<int:program_id>", methods=["PUT"])
def update_program(program_id):
    data = request.get_json()
    program = program_service.update_program(program_id, data)
    if not program:
        return jsonify({"error": "Program not found"}), 404
    return jsonify(program.to_dict()), 200


@bp.route("/<int:program_id>", methods=["DELETE"])
def delete_program(program_id):
    success = program_service.delete_program(program_id)
    if not success:
        return jsonify({"error": "Program not found"}), 404
    return jsonify({"message": "Program deleted"}), 200
