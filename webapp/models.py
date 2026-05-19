from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class SearchHistory(db.Model):
    __tablename__ = "search_history"
    id = db.Column(db.Integer, primary_key=True)
    city = db.Column(db.String(256), nullable=False, index=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)

    def __repr__(self):
        return f"<SearchHistory {self.city} @ {self.timestamp.isoformat()}>"


class FavoriteCity(db.Model):
    __tablename__ = "favorite_city"
    id = db.Column(db.Integer, primary_key=True)
    city = db.Column(db.String(256), nullable=False, unique=True, index=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)

    def __repr__(self):
        return f"<FavoriteCity {self.city} @ {self.created_at.isoformat()}>"
