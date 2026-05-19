from flask import Flask
from flask_sqlalchemy import SQLAlchemy


def create_app():
    app = Flask(__name__, template_folder="templates")
    # SQLite DB in project folder
    app.config.setdefault("SQLALCHEMY_DATABASE_URI", "sqlite:///search_history.db")
    app.config.setdefault("SQLALCHEMY_TRACK_MODIFICATIONS", False)

    from .views import bp
    from .models import db

    db.init_app(app)
    app.register_blueprint(bp)

    # Ensure tables are created
    with app.app_context():
        db.create_all()

    return app
