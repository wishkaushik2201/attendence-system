# app/__init__.py
from flask import Flask
from .models import db
from .routes.student_routes import student_bp
from .routes.users_routes import users_bp

def create_app():
    app = Flask(__name__)

    from .config import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS
    app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS

    db.init_app(app)

    # Register blueprints
    app.register_blueprint(student_bp)
    app.register_blueprint(users_bp)

    return app
