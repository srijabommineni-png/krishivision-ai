import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import create_app


def test_weather_page_renders_with_weather_data():
    app = create_app()
    app.config.update(TESTING=True)

    with app.test_client() as client:
        response = client.get('/weather')

    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert 'Weather Intelligence' in body
    assert 'Farming Advice' in body


def test_home_page_highlights_demo_ready_farming_experience():
    app = create_app()
    app.config.update(TESTING=True)

    with app.test_client() as client:
        response = client.get('/')

    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert 'Intelligent Farming' in body
    assert 'AI Companion' in body


def test_health_endpoint_reports_app_status():
    app = create_app()
    app.config.update(TESTING=True)

    with app.test_client() as client:
        response = client.get('/health')

    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert 'healthy' in body.lower()
