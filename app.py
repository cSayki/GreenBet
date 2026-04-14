"""GreenBet — point d'entrée Flask."""
import os
import secrets
from flask import Flask, render_template, session
from flask_session import Session

import config
from database.db import init_sqlite
from controllers.auth import auth_bp
from controllers.user import user_bp
from controllers.jeu import jeu_bp
from controllers.partie import partie_bp
from controllers.admin import admin_bp

app = Flask(__name__)
app.secret_key = config.SECRET_KEY
app.config["SESSION_TYPE"] = config.SESSION_TYPE
app.config["SESSION_PERMANENT"] = config.SESSION_PERMANENT
app.config["SESSION_FILE_DIR"] = os.path.join(os.path.dirname(__file__), "flask_session")

Session(app)

# Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(jeu_bp)
app.register_blueprint(partie_bp)
app.register_blueprint(admin_bp)

# CSRF token helpers
@app.before_request
def ensure_csrf():
    if "_csrf_token" not in session:
        session["_csrf_token"] = secrets.token_hex(16)

@app.context_processor
def inject_csrf():
    return {"csrf_token": session.get("_csrf_token", "")}


# Index (home)
from flask import Blueprint
main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    return render_template("index.html")

app.register_blueprint(main_bp)


# Error handlers
@app.errorhandler(404)
def not_found(e):
    return render_template("errors/404.html"), 404

@app.errorhandler(403)
def forbidden(e):
    return render_template("errors/403.html"), 403


# Init SQLite on first run
if config.DB_ENGINE == "sqlite":
    os.makedirs(os.path.dirname(config.SQLITE_PATH), exist_ok=True)
    init_sqlite()


if __name__ == "__main__":
    app.run(debug=True)
