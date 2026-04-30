"""
NutriTrack – Flask Backend
Run: python app.py
"""

import os
from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

from models import db
from routes.food import food_bp
from routes.log import log_bp
from routes.goals import goals_bp

load_dotenv()


def create_app():
    app = Flask(__name__)

    # ── Database ──────────────────────────────────────────────────────────────
    db_url = os.getenv(
        "DATABASE_URL",
        "sqlite:///nutritrack.db",  # SQLite fallback for local dev
    )
    # Heroku-style postgres:// → postgresql://
    if db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)

    app.config["SQLALCHEMY_DATABASE_URI"] = db_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
        "pool_pre_ping": True,
        "pool_recycle": 300,
    }

    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # ── Blueprints ────────────────────────────────────────────────────────────
    app.register_blueprint(food_bp, url_prefix="/api/food")
    app.register_blueprint(log_bp, url_prefix="/api/log")
    app.register_blueprint(goals_bp, url_prefix="/api/goals")

    # ── Frontend ──────────────────────────────────────────────────────────────
    @app.get("/")
    def index():
        return app.send_static_file("index.html")

    # ── Health check ──────────────────────────────────────────────────────────
    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok"})

    # ── Error handlers ────────────────────────────────────────────────────────
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Not found"}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"error": "Internal server error"}), 500

    # ── Init DB + seed ────────────────────────────────────────────────────────
    with app.app_context():
        db.create_all()
        _seed_if_empty()

    return app


def _seed_if_empty():
    from models import FoodItem, DailyGoal
    from seed_data import SEED_FOODS

    if FoodItem.query.first():
        return

    for f in SEED_FOODS:
        db.session.add(FoodItem(**f))

    if not DailyGoal.query.first():
        db.session.add(DailyGoal())

    db.session.commit()
    print(f"Seeded {len(SEED_FOODS)} foods and default goals.")


if __name__ == "__main__":
    app = create_app()
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "1") == "1"
    print(f"NutriTrack running on http://localhost:{port}")
    app.run(host="0.0.0.0", port=port, debug=debug)
