from flask import Blueprint, render_template, request, redirect, url_for
from api.weather_api import WeatherAPIError, fetch_weather
from .models import db, SearchHistory, FavoriteCity
from datetime import datetime

bp = Blueprint("main", __name__, template_folder="templates")


def get_error_message(error: WeatherAPIError) -> str:
    error_text = str(error)
    if "kosong" in error_text.lower():
        return "Nama kota kosong. Harap masukkan nama kota sebelum mencari."
    if "tidak ditemukan" in error_text.lower():
        return "Kota tidak ditemukan. Periksa ejaan atau coba kota lain."
    if "api key" in error_text.lower() or "invalid" in error_text.lower():
        return "Kunci API tidak valid. Periksa konfigurasi OPENWEATHER_API_KEY."
    if "jaringan" in error_text.lower() or "gagal memanggil api" in error_text.lower():
        return "Terjadi masalah koneksi. Periksa internet atau coba lagi nanti."
    return error_text


@bp.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None
    city = ""
    history = []
    favorites = []
    favorite_cities = []
    if request.method == "POST":
        city = request.form.get("city", "").strip()
        try:
            weather = fetch_weather(city)
            entry = SearchHistory(city=city, timestamp=datetime.utcnow())
            db.session.add(entry)
            db.session.commit()
        except WeatherAPIError as e:
            error = get_error_message(e)
        except Exception:
            db.session.rollback()
            error = "Gagal menyimpan riwayat. Coba lagi." 

    try:
        history = (
            SearchHistory.query.order_by(SearchHistory.timestamp.desc()).limit(10).all()
        )
        favorites = FavoriteCity.query.order_by(FavoriteCity.created_at.desc()).all()
        favorite_cities = [favorite.city for favorite in favorites]
    except Exception:
        history = []
        favorites = []
        favorite_cities = []

    return render_template(
        "index.html",
        weather=weather,
        error=error,
        city=city,
        history=history,
        favorites=favorites,
        favorite_cities=favorite_cities,
    )


@bp.route("/history/delete/<int:entry_id>", methods=["POST"])
def delete_history(entry_id):
    try:
        item = SearchHistory.query.get(entry_id)
        if item:
            db.session.delete(item)
            db.session.commit()
    except Exception:
        db.session.rollback()
    return redirect(url_for("main.index"))


@bp.route("/history/delete_all", methods=["POST"])
def delete_all_history():
    try:
        SearchHistory.query.delete()
        db.session.commit()
    except Exception:
        db.session.rollback()
    return redirect(url_for("main.index"))


@bp.route("/favorite/toggle", methods=["POST"])
def toggle_favorite():
    city = request.form.get("city", "").strip()
    if not city:
        return redirect(url_for("main.index"))

    existing = FavoriteCity.query.filter_by(city=city).first()
    try:
        if existing:
            db.session.delete(existing)
        else:
            favorite = FavoriteCity(city=city)
            db.session.add(favorite)
        db.session.commit()
    except Exception:
        db.session.rollback()
    return redirect(url_for("main.index"))
