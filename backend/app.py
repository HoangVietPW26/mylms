import os
from flask import Flask
from db import db
from config import config


def create_app(config_name=None):
    if config_name is None:
        config_name = os.getenv("FLASK_ENV", "default")

    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)

    # Register blueprints
    from routes.program_routes import bp as program_bp
    from routes.class_routes import bp as class_bp
    from routes.course_routes import bp as course_bp
    from routes.student_routes import bp as student_bp

    app.register_blueprint(program_bp)
    app.register_blueprint(class_bp)
    app.register_blueprint(course_bp)
    app.register_blueprint(student_bp)

    # Create tables on first run
    with app.app_context():
        db.create_all()

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
