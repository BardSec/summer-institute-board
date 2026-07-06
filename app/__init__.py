"""Application factory for the Summer Institute message board."""
import os

from flask import Flask
from flask_wtf import CSRFProtect

from .extensions import db
from .routes import board_bp

csrf = CSRFProtect()


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-me")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Conference name is configurable so the board can be reused for other events.
    app.config["EVENT_NAME"] = os.environ.get("EVENT_NAME", "Summer Institute")

    db.init_app(app)
    csrf.init_app(app)

    app.register_blueprint(board_bp)

    with app.app_context():
        # Simple open board — no migrations needed; create tables on first boot.
        db.create_all()

    return app
