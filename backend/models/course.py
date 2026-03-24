from db import db

# Association table: Program <-> Course (n..n)
program_courses = db.Table(
    "program_courses",
    db.Column("program_id", db.Integer, db.ForeignKey("programs.id"), primary_key=True),
    db.Column("course_id", db.Integer, db.ForeignKey("courses.id"), primary_key=True),
)

# Association table: Student <-> Course (n..n)
student_courses = db.Table(
    "student_courses",
    db.Column("student_id", db.Integer, db.ForeignKey("students.id"), primary_key=True),
    db.Column("course_id", db.Integer, db.ForeignKey("courses.id"), primary_key=True),
)


class Course(db.Model):
    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    code = db.Column(db.String(20), nullable=False, unique=True)
    description = db.Column(db.Text)
    credits = db.Column(db.Integer, default=3)

    # Many courses <-> many programs
    programs = db.relationship("Program", secondary="program_courses", back_populates="courses", lazy="select")
    # Many courses <-> many students
    students = db.relationship("Student", secondary="student_courses", back_populates="courses", lazy="select")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "code": self.code,
            "description": self.description,
            "credits": self.credits,
        }
