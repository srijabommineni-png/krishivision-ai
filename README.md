# KrishiVision AI

KrishiVision AI is a smart farming assistant built as a hackathon-ready Flask application. It provides a polished foundation for crop disease detection workflows, field insights, weather awareness, and future AI enhancements.

## Features
- Modern agriculture-themed landing page
- Disease detection upload experience
- Smart dashboard layout
- Weather, chatbot, history, and settings pages
- SQLite-backed database structure
- Modular Flask architecture

## Project Structure
- app.py - Flask app entry point
- config.py - configuration settings
- models.py - database models
- routes.py - application routes
- helpers.py - upload and filename helpers
- templates/ - HTML pages
- static/ - CSS, JavaScript, and images
- uploads/ - uploaded files
- database/ - SQLite database files

## Installation
1. Create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python app.py
   ```
4. Verify the service:
   ```bash
   curl http://127.0.0.1:5000/health
   ```

## Demo Notes
- The app runs in a practical demo mode when AI API keys are not configured.
- Disease prediction falls back to a structured agricultural response rather than crashing.
- Weather intelligence uses safe fallback data when the API key or network is unavailable.

## Tech Stack
- Flask
- Flask-SQLAlchemy
- SQLite
- Bootstrap 5
- OpenAI-compatible AI integration
- Requests-based weather support
