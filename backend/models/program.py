from db import db


class Program(db.Model):
    __tablename__ = "programs"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False, unique=True)
    description = db.Column(db.Text)

    # One program has many classes
    classes = db.relationship("Class", back_populates="program", lazy="select")
    # One program has many students
    students = db.relationship("Student", back_populates="program", lazy="select")
    # Many programs <-> many courses
    courses = db.relationship("Course", secondary="program_courses", back_populates="programs", lazy="select")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
        }
