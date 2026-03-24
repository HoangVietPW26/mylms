from db import db
from models.student import Student
from models.course import Course


def get_all_students():
    return Student.query.all()


def get_student_by_id(student_id):
    return Student.query.get(student_id)


def get_students_by_class(class_id):
    return Student.query.filter_by(class_id=class_id).all()


def get_students_by_program(program_id):
    return Student.query.filter_by(program_id=program_id).all()


def create_student(data):
    student = Student(
        student_id=data["student_id"],
        full_name=data["full_name"],
        email=data["email"],
        class_id=data["class_id"],
        program_id=data["program_id"],
    )
    db.session.add(student)
    db.session.commit()
    return student


def update_student(student_id, data):
    student = Student.query.get(student_id)
    if not student:
        return None
    for field in ("student_id", "full_name", "email", "class_id", "program_id"):
        if field in data:
            setattr(student, field, data[field])
    db.session.commit()
    return student


def delete_student(student_id):
    student = Student.query.get(student_id)
    if not student:
        return False
    db.session.delete(student)
    db.session.commit()
    return True


def enroll_student(student_id, course_ids):
    student = Student.query.get(student_id)
    if not student:
        return None
    courses = Course.query.filter(Course.id.in_(course_ids)).all()
    student.courses = courses
    db.session.commit()
    return student


def get_student_courses(student_id):
    student = Student.query.get(student_id)
    if not student:
        return None
    return student.courses
