import os
import secrets
from functools import wraps
from pathlib import Path

from flask import abort, current_app, g, redirect, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in current_app.config["ALLOWED_EXTENSIONS"]


def ensure_upload_dir():
    upload_dir = Path(current_app.config["UPLOAD_FOLDER"])
    upload_dir.mkdir(parents=True, exist_ok=True)
    return upload_dir


def secure_filename(filename):
    _, ext = os.path.splitext(filename)
    random_hex = secrets.token_hex(8)
    return f"{random_hex}{ext.lower()}"


def hash_password(password: str) -> str:
    return generate_password_hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return check_password_hash(password_hash, password)


def login_user(user_id: int):
    session["user_id"] = user_id


def logout_user():
    session.pop("user_id", None)


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if not session.get("user_id"):
            return redirect(url_for("main.login", next=request.path))
        return view(*args, **kwargs)
    return wrapped_view


def load_current_user(user_model):
    user = None
    if "user_id" in session:
        user = user_model.query.get(session["user_id"])
    return user
