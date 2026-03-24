from flask import Blueprint, request, jsonify
from services import student_service

bp = Blueprint("students", __name__, url_prefix="/api/students")


@bp.route("/", methods=["GET"])
def list_students():
    class_id = request.args.get("class_id", type=int)
    program_id = request.args.get("program_id", type=int)
    if class_id:
        students = student_service.get_students_by_class(class_id)
    elif program_id:
        students = student_service.get_students_by_program(program_id)
    else:
        students = student_service.get_all_students()
    return jsonify([s.to_dict() for s in students]), 200


@bp.route("/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = student_service.get_student_by_id(student_id)
    if not student:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student.to_dict()), 200


@bp.route("/", methods=["POST"])
def create_student():
    data = request.get_json()
    required = ("student_id", "full_name", "email", "class_id", "program_id")
    if not data or not all(data.get(f) for f in required):
        return jsonify({"error": f"Required fields: {', '.join(required)}"}), 400
    student = student_service.create_student(data)
    return jsonify(student.to_dict()), 201


@bp.route("/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()
    student = student_service.update_student(student_id, data)
    if not student:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student.to_dict()), 200


@bp.route("/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    success = student_service.delete_student(student_id)
    if not success:
        return jsonify({"error": "Student not found"}), 404
    return jsonify({"message": "Student deleted"}), 200


@bp.route("/<int:student_id>/enroll", methods=["PUT"])
def enroll_student(student_id):
    data = request.get_json()
    course_ids = data.get("course_ids", [])
    student = student_service.enroll_student(student_id, course_ids)
    if not student:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student.to_dict()), 200


@bp.route("/<int:student_id>/courses", methods=["GET"])
def get_student_courses(student_id):
    courses = student_service.get_student_courses(student_id)
    if courses is None:
        return jsonify({"error": "Student not found"}), 404
    return jsonify([c.to_dict() for c in courses]), 200
