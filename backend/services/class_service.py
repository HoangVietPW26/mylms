from db import db
from models.class_ import Class


def get_all_classes():
    return Class.query.all()


def get_class_by_id(class_id):
    return Class.query.get(class_id)


def get_classes_by_program(program_id):
    return Class.query.filter_by(program_id=program_id).all()


def create_class(data):
    class_ = Class(
        name=data["name"],
        program_id=data["program_id"],
    )
    db.session.add(class_)
    db.session.commit()
    return class_


def update_class(class_id, data):
    class_ = Class.query.get(class_id)
    if not class_:
        return None
    if "name" in data:
        class_.name = data["name"]
    if "program_id" in data:
        class_.program_id = data["program_id"]
    db.session.commit()
    return class_


def delete_class(class_id):
    class_ = Class.query.get(class_id)
    if not class_:
        return False
    db.session.delete(class_)
    db.session.commit()
    return True
