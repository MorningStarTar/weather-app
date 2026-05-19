from flask import Blueprint, render_template, request
from api.weather_api import WeatherAPIError, fetch_weather
from .models import db, SearchHistory
from datetime import datetime

bp = Blueprint("main", __name__, template_folder="templates")


@bp.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None
    city = ""
    history = []
    if request.method == "POST":
        city = request.form.get("city", "").strip()
        try:
            weather = fetch_weather(city)
            # Save search to history
            try:
                entry = SearchHistory(city=city, timestamp=datetime.utcnow())
                db.session.add(entry)
                db.session.commit()
            except Exception:
                db.session.rollback()
        except WeatherAPIError as e:
            error = str(e)

    # Load last 10 searches
    try:
        history = (
            SearchHistory.query.order_by(SearchHistory.timestamp.desc()).limit(10).all()
        )
    except Exception:
        history = []

    return render_template("index.html", weather=weather, error=error, city=city, history=history)
