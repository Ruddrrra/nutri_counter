from datetime import date
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class FoodItem(db.Model):
    __tablename__ = "food_items"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    category = db.Column(db.String(60), nullable=False, default="General")
    calories = db.Column(db.Float, nullable=False)
    protein = db.Column(db.Float, nullable=False, default=0)
    carbs = db.Column(db.Float, nullable=False, default=0)
    fat = db.Column(db.Float, nullable=False, default=0)
    fiber = db.Column(db.Float, nullable=False, default=0)
    serving_size = db.Column(db.Float, nullable=False, default=100)
    serving_unit = db.Column(db.String(20), nullable=False, default="g")

    logs = db.relationship("FoodLog", back_populates="food", lazy="dynamic")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "calories": self.calories,
            "protein": self.protein,
            "carbs": self.carbs,
            "fat": self.fat,
            "fiber": self.fiber,
            "serving_size": self.serving_size,
            "serving_unit": self.serving_unit,
        }


class FoodLog(db.Model):
    __tablename__ = "food_logs"

    id = db.Column(db.Integer, primary_key=True)
    food_id = db.Column(db.Integer, db.ForeignKey("food_items.id"), nullable=True)
    log_date = db.Column(db.Date, nullable=False, default=date.today)
    meal_type = db.Column(db.String(20), nullable=False, default="snack")
    quantity = db.Column(db.Float, nullable=False, default=1.0)

    # Snapshot fields (for custom entries or if food is later deleted)
    food_name = db.Column(db.String(120), nullable=False)
    calories = db.Column(db.Float, nullable=False)
    protein = db.Column(db.Float, nullable=False, default=0)
    carbs = db.Column(db.Float, nullable=False, default=0)
    fat = db.Column(db.Float, nullable=False, default=0)
    fiber = db.Column(db.Float, nullable=False, default=0)

    food = db.relationship("FoodItem", back_populates="logs")

    def to_dict(self):
        return {
            "id": self.id,
            "food_id": self.food_id,
            "food_name": self.food_name,
            "log_date": self.log_date.isoformat(),
            "meal_type": self.meal_type,
            "quantity": self.quantity,
            "calories": round(self.calories * self.quantity, 1),
            "protein": round(self.protein * self.quantity, 1),
            "carbs": round(self.carbs * self.quantity, 1),
            "fat": round(self.fat * self.quantity, 1),
            "fiber": round(self.fiber * self.quantity, 1),
        }


class DailyGoal(db.Model):
    __tablename__ = "daily_goals"

    id = db.Column(db.Integer, primary_key=True)
    calories = db.Column(db.Float, nullable=False, default=2000)
    protein = db.Column(db.Float, nullable=False, default=150)
    carbs = db.Column(db.Float, nullable=False, default=250)
    fat = db.Column(db.Float, nullable=False, default=65)
    fiber = db.Column(db.Float, nullable=False, default=25)

    def to_dict(self):
        return {
            "calories": self.calories,
            "protein": self.protein,
            "carbs": self.carbs,
            "fat": self.fat,
            "fiber": self.fiber,
        }
