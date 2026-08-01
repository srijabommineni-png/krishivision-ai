from pathlib import Path

from models import db
from sqlalchemy import text
import logging

logger = logging.getLogger(__name__)


def init_db(app):
    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)
    Path(app.root_path, "database").mkdir(parents=True, exist_ok=True)
    # Create any missing tables declared by SQLAlchemy models
    db.create_all()
    # Ensure `prediction_history` has required columns; add missing ones without dropping data
    try:
        engine = db.engine
        with engine.connect() as conn:
            # Check existing columns
            res = conn.execute(text("PRAGMA table_info('prediction_history')"))
            existing = {row[1] for row in res.fetchall()} if res is not None else set()

            # Desired columns and their SQL definitions for ALTER TABLE
            desired = {
                "crop": "VARCHAR(120) NOT NULL DEFAULT ''",
                "disease_name": "VARCHAR(160) NOT NULL DEFAULT ''",
                "confidence": "REAL DEFAULT 0.0",
                "severity": "VARCHAR(60) DEFAULT 'Moderate'",
                "treatment": "TEXT DEFAULT ''",
                "pesticide": "VARCHAR(160) DEFAULT ''",
                "image_path": "VARCHAR(255) DEFAULT ''",
                "created_at": "DATETIME DEFAULT (CURRENT_TIMESTAMP)",
            }

            for col, definition in desired.items():
                if col not in existing:
                    sql = f"ALTER TABLE prediction_history ADD COLUMN {col} {definition};"
                    logger.info("Adding missing column to prediction_history: %s", col)
                    conn.execute(text(sql))
    except Exception as exc:
        logger.exception("Database migration step failed: %s", exc)


def ensure_prediction_history_columns(app):
    """Ensure the `prediction_history` table has the required columns.

    This can be called at runtime before inserting rows to auto-migrate older DBs.
    """
    try:
        engine = db.engine
        with engine.connect() as conn:
            res = conn.execute(text("PRAGMA table_info('prediction_history')"))
            existing = {row[1] for row in res.fetchall()} if res is not None else set()

            desired = {
                "crop": "VARCHAR(120) NOT NULL DEFAULT ''",
                "disease_name": "VARCHAR(160) NOT NULL DEFAULT ''",
                "confidence": "REAL DEFAULT 0.0",
                "severity": "VARCHAR(60) DEFAULT 'Moderate'",
                "treatment": "TEXT DEFAULT ''",
                "pesticide": "VARCHAR(160) DEFAULT ''",
                "image_path": "VARCHAR(255) DEFAULT ''",
                "created_at": "DATETIME DEFAULT (CURRENT_TIMESTAMP)",
            }

            for col, definition in desired.items():
                if col not in existing:
                    sql = f"ALTER TABLE prediction_history ADD COLUMN {col} {definition};"
                    logger.info("Adding missing column to prediction_history (runtime): %s", col)
                    conn.execute(text(sql))
    except Exception as exc:
        logger.exception("Runtime migration for prediction_history failed: %s", exc)
