from db import db


class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(20), nullable=False, unique=True)
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), nullable=False, unique=True)
    class_id = db.Column(db.Integer, db.ForeignKey("classes.id"), nullable=False)
    program_id = db.Column(db.Integer, db.ForeignKey("programs.id"), nullable=False)

    # Each student belongs to one class
    class_ = db.relationship("Class", back_populates="students")
    # Each student belongs to one program
    program = db.relationship("Program", back_populates="students")
    # Many students <-> many courses
    courses = db.relationship("Course", secondary="student_courses", back_populates="students", lazy="select")

    def to_dict(self):
        return {
            "id": self.id,
            "student_id": self.student_id,
            "full_name": self.full_name,
            "email": self.email,
            "class_id": self.class_id,
            "program_id": self.program_id,
        }
