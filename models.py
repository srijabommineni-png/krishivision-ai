from datetime import datetime
from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False, unique=True)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    profile = db.relationship("UserProfile", back_populates="user", uselist=False)
    prediction_history = db.relationship("PredictionHistory", back_populates="user", lazy="dynamic")
    crop_recommendations = db.relationship("CropRecommendation", back_populates="user", lazy="dynamic")
    fertilizer_recommendations = db.relationship("FertilizerRecommendation", back_populates="user", lazy="dynamic")
    calendar_events = db.relationship("CalendarEvent", back_populates="user", lazy="dynamic")
    alerts = db.relationship("Alert", back_populates="user", lazy="dynamic")
    bookmarks = db.relationship("Bookmark", back_populates="user", lazy="dynamic")
    settings = db.relationship("Settings", back_populates="user", uselist=False)

class UserProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), unique=True, nullable=False)
    phone = db.Column(db.String(30), default="")
    village = db.Column(db.String(120), default="")
    district = db.Column(db.String(120), default="")
    state = db.Column(db.String(120), default="")
    preferred_language = db.Column(db.String(30), default="en")
    farm_size = db.Column(db.Float, default=1.0)
    main_crops = db.Column(db.String(255), default="")
    profile_photo = db.Column(db.String(255), default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="profile")

class PredictionHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    crop = db.Column(db.String(120), nullable=False)
    disease_name = db.Column(db.String(160), nullable=False)
    confidence = db.Column(db.Float, default=0.0)
    severity = db.Column(db.String(60), default="Moderate")
    treatment = db.Column(db.Text, default="")
    pesticide = db.Column(db.String(160), default="")
    image_path = db.Column(db.String(255), default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="prediction_history")

class WeatherHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    temperature = db.Column(db.Float, default=0.0)
    humidity = db.Column(db.Float, default=0.0)
    rainfall = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class MoistureHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    value = db.Column(db.Float, default=0.0)
    location = db.Column(db.String(120), default="Field A")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class ChatHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    role = db.Column(db.String(20), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Settings(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    theme = db.Column(db.String(30), default="light")
    language = db.Column(db.String(30), default="en")
    notifications = db.Column(db.Boolean, default=True)
    offline_mode = db.Column(db.Boolean, default=False)
    voice_enabled = db.Column(db.Boolean, default=False)
    irrigation_enabled = db.Column(db.Boolean, default=False)
    voice_speed = db.Column(db.Float, default=1.0)

    user = db.relationship("User", back_populates="settings")

class CropRecommendation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    city = db.Column(db.String(120), default="")
    season = db.Column(db.String(50), default="")
    recommended_crops = db.Column(db.String(255), default="")
    recommendation_score = db.Column(db.Integer, default=0)
    reason = db.Column(db.Text, default="")
    expected_yield = db.Column(db.String(80), default="")
    expected_water_requirement = db.Column(db.String(80), default="")
    best_planting_time = db.Column(db.String(80), default="")
    best_harvest_time = db.Column(db.String(80), default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="crop_recommendations")

class FertilizerRecommendation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    detected_crop = db.Column(db.String(120), default="")
    detected_disease = db.Column(db.String(120), default="")
    growth_stage = db.Column(db.String(120), default="")
    weather_conditions = db.Column(db.String(120), default="")
    organic_fertilizer = db.Column(db.String(255), default="")
    chemical_fertilizer = db.Column(db.String(255), default="")
    npk_ratio = db.Column(db.String(60), default="")
    micronutrients = db.Column(db.String(120), default="")
    application_method = db.Column(db.String(255), default="")
    application_schedule = db.Column(db.String(255), default="")
    estimated_cost = db.Column(db.String(80), default="")
    safety_instructions = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="fertilizer_recommendations")

class CalendarEvent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    title = db.Column(db.String(160), nullable=False)
    date = db.Column(db.String(20), nullable=False)
    event_type = db.Column(db.String(60), default="task")
    description = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="calendar_events")

class Bookmark(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    category = db.Column(db.String(80), default="general")
    title = db.Column(db.String(160), default="")
    reference = db.Column(db.String(255), default="")
    details = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="bookmarks")

class Alert(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    title = db.Column(db.String(160), nullable=False)
    message = db.Column(db.Text, nullable=False)
    severity = db.Column(db.String(30), default="info")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="alerts")

class Report(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(160), nullable=False)
    summary = db.Column(db.Text, nullable=False)
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)