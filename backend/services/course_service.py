from db import db
from models.course import Course
from models.program import Program


def get_all_courses():
    return Course.query.all()


def get_course_by_id(course_id):
    return Course.query.get(course_id)


def get_courses_by_program(program_id):
    program = Program.query.get(program_id)
    if not program:
        return None
    return program.courses


def create_course(data):
    course = Course(
        name=data["name"],
        code=data["code"],
        description=data.get("description"),
        credits=data.get("credits", 3),
    )
    if "program_ids" in data:
        programs = Program.query.filter(Program.id.in_(data["program_ids"])).all()
        course.programs = programs
    db.session.add(course)
    db.session.commit()
    return course


def update_course(course_id, data):
    course = Course.query.get(course_id)
    if not course:
        return None
    for field in ("name", "code", "description", "credits"):
        if field in data:
            setattr(course, field, data[field])
    if "program_ids" in data:
        programs = Program.query.filter(Program.id.in_(data["program_ids"])).all()
        course.programs = programs
    db.session.commit()
    return course


def delete_course(course_id):
    course = Course.query.get(course_id)
    if not course:
        return False
    db.session.delete(course)
    db.session.commit()
    return True


def assign_programs(course_id, program_ids):
    course = Course.query.get(course_id)
    if not course:
        return None
    programs = Program.query.filter(Program.id.in_(program_ids)).all()
    course.programs = programs
    db.session.commit()
    return course
