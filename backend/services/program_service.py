from db import db
from models.program import Program


def get_all_programs():
    return Program.query.all()


def get_program_by_id(program_id):
    return Program.query.get(program_id)


def create_program(data):
    program = Program(
        name=data["name"],
        description=data.get("description"),
    )
    db.session.add(program)
    db.session.commit()
    return program


def update_program(program_id, data):
    program = Program.query.get(program_id)
    if not program:
        return None
    if "name" in data:
        program.name = data["name"]
    if "description" in data:
        program.description = data["description"]
    db.session.commit()
    return program


def delete_program(program_id):
    program = Program.query.get(program_id)
    if not program:
        return False
    db.session.delete(program)
    db.session.commit()
    return True
