from flask import Blueprint, request, jsonify
from services import course_service

bp = Blueprint("courses", __name__, url_prefix="/api/courses")


@bp.route("/", methods=["GET"])
def list_courses():
    program_id = request.args.get("program_id", type=int)
    if program_id:
        courses = course_service.get_courses_by_program(program_id)
        if courses is None:
            return jsonify({"error": "Program not found"}), 404
    else:
        courses = course_service.get_all_courses()
    return jsonify([c.to_dict() for c in courses]), 200


@bp.route("/<int:course_id>", methods=["GET"])
def get_course(course_id):
    course = course_service.get_course_by_id(course_id)
    if not course:
        return jsonify({"error": "Course not found"}), 404
    return jsonify(course.to_dict()), 200


@bp.route("/", methods=["POST"])
def create_course():
    data = request.get_json()
    if not data or not data.get("name") or not data.get("code"):
        return jsonify({"error": "name and code are required"}), 400
    course = course_service.create_course(data)
    return jsonify(course.to_dict()), 201


@bp.route("/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    data = request.get_json()
    course = course_service.update_course(course_id, data)
    if not course:
        return jsonify({"error": "Course not found"}), 404
    return jsonify(course.to_dict()), 200


@bp.route("/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    success = course_service.delete_course(course_id)
    if not success:
        return jsonify({"error": "Course not found"}), 404
    return jsonify({"message": "Course deleted"}), 200


@bp.route("/<int:course_id>/programs", methods=["PUT"])
def assign_programs(course_id):
    data = request.get_json()
    program_ids = data.get("program_ids", [])
    course = course_service.assign_programs(course_id, program_ids)
    if not course:
        return jsonify({"error": "Course not found"}), 404
    return jsonify(course.to_dict()), 200
