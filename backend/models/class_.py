from db import db


class Class(db.Model):
    __tablename__ = "classes"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    program_id = db.Column(db.Integer, db.ForeignKey("programs.id"), nullable=False)

    # Each class belongs to one program
    program = db.relationship("Program", back_populates="classes")
    # One class has many students
    students = db.relationship("Student", back_populates="class_", lazy="select")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "program_id": self.program_id,
        }
