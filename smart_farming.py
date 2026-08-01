import math
from datetime import date, datetime, timedelta
from typing import Dict, List, Optional


def get_season(month: int) -> str:
    if month in (12, 1, 2):
        return "Winter"
    if month in (3, 4, 5):
        return "Spring"
    if month in (6, 7, 8):
        return "Monsoon"
    return "Autumn"


def recommend_crops(
    temperature: float,
    humidity: float,
    rainfall: float,
    soil_moisture: float,
    season: Optional[str] = None,
    previous_crop_history: Optional[str] = None,
    farm_size: float = 1.0,
) -> Dict[str, object]:
    season = season or get_season(date.today().month)
    common_recommendations = []
    score = 75
    reason = []

    if season == "Monsoon":
        common_recommendations = ["Rice", "Maize", "Millet"]
        reason.append("Monsoon season with warm temperatures and high rainfall favors paddy and coarse cereals.")
    elif season == "Winter":
        common_recommendations = ["Wheat", "Mustard", "Carrot"]
        reason.append("Cooler winter conditions support wheat, mustard and root vegetables.")
    elif season == "Spring":
        common_recommendations = ["Tomato", "Okra", "Chilli"]
        reason.append("Moderate temperature and rising sunshine allow solanaceous crops to perform well.")
    else:
        common_recommendations = ["Sugarcane", "Cotton", "Groundnut"]
        reason.append("Autumn period can support oilseeds and fiber crops with good soil moisture.")

    if temperature > 34:
        score -= 10
        reason.append("High temperature may stress sensitive crops, favoring heat-tolerant varieties.")
    if humidity > 80:
        score -= 5
        reason.append("High humidity increases disease risk, so choose robust varieties with good canopy airflow.")
    if rainfall < 10:
        score -= 8
        reason.append("Low rainfall suggests irrigated crops or drought-tolerant choices.")
    if soil_moisture < 30:
        score -= 12
        reason.append("Dry soil means moisture scheduling is critical to support early crop growth.")

    if previous_crop_history:
        reason.append(f"Previous crop history: {previous_crop_history}. Use crop rotation to maintain soil health.")

    score = max(50, min(95, score))
    expected_yield = round(max(0.8, min(4.0, (100 - abs(28 - temperature)) / 30 + soil_moisture / 120)) * farm_size, 2)
    expected_water_requirement = f"{round(max(200, min(1200, soil_moisture * 12 + rainfall * 4)), 1)} L/acre"
    planting_time = f"Next {season} window, within 1-2 weeks"
    harvest_time = f"Approximately {90 + (5 if season == 'Winter' else 0)} days after planting"

    return {
        "recommended_crops": common_recommendations,
        "recommendation_score": score,
        "reason": " ".join(reason),
        "expected_yield": f"{expected_yield} tons per acre",
        "expected_water_requirement": expected_water_requirement,
        "best_planting_time": planting_time,
        "best_harvest_time": harvest_time,
        "season": season,
    }


def recommend_fertilizer(
    detected_crop: str,
    detected_disease: Optional[str],
    growth_stage: str,
    temperature: float,
    humidity: float,
) -> Dict[str, object]:
    crop_key = detected_crop.lower()
    disease_key = detected_disease.lower() if detected_disease else ""
    organic = "Compost-enriched farmyard manure"
    chemical = "Urea + DAP blend"
    npk = "10-26-26"
    micronutrients = "Zinc, Boron"
    schedule = "Apply twice during early growth stage, once before flowering."
    method = "Soil application around root zone"
    cost = 1200.0
    safety = "Wear gloves and avoid inhaling dust. Keep children away from treated areas."

    if "rice" in crop_key:
        organic = "Rice straw compost with neem cake"
        chemical = "Urea and SSP"
        npk = "16-16-8"
        micronutrients = "Zinc, Iron"
    elif "wheat" in crop_key:
        organic = "Farmyard manure with biochar"
        chemical = "DAP and MOP"
        npk = "20-20-0"
        micronutrients = "Sulfur, Zinc"
    elif "tomato" in crop_key or "chilli" in crop_key:
        organic = "Vermicompost and neem cake"
        chemical = "Nitrogen-rich foliar feed"
        npk = "12-32-16"
        micronutrients = "Magnesium, Calcium"

    if disease_key and "blight" in disease_key:
        schedule = "Apply foliar nutrient spray every 10 days and avoid overhead irrigation."
        cost += 450
        safety = "Use protective clothing and wash hands after application."
    elif disease_key and "spot" in disease_key:
        schedule = "Apply at early morning for good absorption; repeat after 12 days if needed."

    if growth_stage.lower() in ("flowering", "fruiting"):
        schedule = "Use foliar spray every 8-10 days and support soil nutrition with side dressings."
        cost += 300

    return {
        "detected_crop": detected_crop,
        "detected_disease": detected_disease or "None",
        "growth_stage": growth_stage,
        "weather_conditions": f"Temp {temperature}°C, Humidity {humidity}%",
        "organic_fertilizer": organic,
        "chemical_fertilizer": chemical,
        "npk_ratio": npk,
        "micronutrients": micronutrients,
        "application_method": method,
        "application_schedule": schedule,
        "estimated_cost": f"₹{cost:.0f}",
        "safety_instructions": safety,
    }


def generate_calendar_events(crop_name: str, planting_date: date, season: str) -> List[Dict[str, object]]:
    events = []
    events.append({
        "title": "Seed Sowing",
        "date": planting_date.isoformat(),
        "type": "sowing",
        "description": f"Sow {crop_name} seeds during the optimal {season} window.",
    })
    events.append({
        "title": "First Watering",
        "date": (planting_date + timedelta(days=3)).isoformat(),
        "type": "watering",
        "description": "Check moisture and irrigate lightly after germination.",
    })
    events.append({
        "title": "Fertilizer Application",
        "date": (planting_date + timedelta(days=21)).isoformat(),
        "type": "fertilizer",
        "description": "Apply the first fertilizer dose at the vegetative stage.",
    })
    events.append({
        "title": "Disease Inspection",
        "date": (planting_date + timedelta(days=28)).isoformat(),
        "type": "inspection",
        "description": "Inspect leaves and stems for early disease symptoms.",
    })
    events.append({
        "title": "Harvest Window Begins",
        "date": (planting_date + timedelta(days=90)).isoformat(),
        "type": "harvest",
        "description": "Prepare for harvest when pods and grains mature.",
    })
    return events


def estimate_costs(
    farm_size: float,
    fertilizer_cost: float,
    water_rate: float = 5.0,
    expected_yield: float = 1.0,
    crop_value_per_ton: float = 22000.0,
    early_detection_saving: float = 1500.0,
) -> Dict[str, object]:
    pesticide_cost = round(farm_size * 600, 2)
    fertilizer_cost = round(fertilizer_cost, 2)
    water_consumption_cost = round(farm_size * water_rate * 30, 2)
    expected_profit = round(expected_yield * crop_value_per_ton - (pesticide_cost + fertilizer_cost + water_consumption_cost), 2)
    estimated_savings = round(early_detection_saving * farm_size, 2)

    return {
        "pesticide_cost": f"₹{pesticide_cost:.0f}",
        "fertilizer_cost": f"₹{fertilizer_cost:.0f}",
        "water_consumption_cost": f"₹{water_consumption_cost:.0f}",
        "expected_yield": f"{expected_yield:.2f} tons",
        "estimated_profit": f"₹{expected_profit:.0f}",
        "estimated_savings": f"₹{estimated_savings:.0f}",
    }


def build_alerts(
    temperature: float,
    humidity: float,
    rainfall: float,
    soil_moisture: float,
    disease_severity: Optional[str] = None,
    upcoming_events: Optional[List[Dict[str, object]]] = None,
) -> List[Dict[str, object]]:
    alerts = []
    if rainfall > 40:
        alerts.append({"title": "Heavy Rain", "message": "Heavy rain expected. Secure young plants and check field drainage.", "severity": "high"})
    if temperature > 38:
        alerts.append({"title": "Extreme Temperature", "message": "High daytime heat detected. Increase irrigation and shade vulnerable crops.", "severity": "high"})
    if soil_moisture < 30:
        alerts.append({"title": "Low Moisture", "message": "Soil moisture is low. Schedule a watering cycle soon.", "severity": "medium"})
    if disease_severity and disease_severity.lower() in ("high", "severe", "critical"):
        alerts.append({"title": "Disease Severity", "message": "Severe disease activity detected. Treat the affected area immediately.", "severity": "high"})
    if upcoming_events:
        for event in upcoming_events[:2]:
            if event["type"] in ("fertilizer", "harvest", "watering", "inspection"):
                alerts.append({"title": f"Reminder: {event['title']}", "message": event["description"], "severity": "info"})
    if not alerts:
        alerts.append({"title": "Farm Status Normal", "message": "All core systems are stable. Continue regular monitoring.", "severity": "low"})
    return alerts
