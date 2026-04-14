import os
import secrets

# Flask secret key — always use a random key in production
SECRET_KEY = os.environ.get("SECRET_KEY", secrets.token_hex(32))

# --- Database ---
# Switch between SQLite (dev) and MySQL (prod) via environment variable
DB_ENGINE = os.environ.get("DB_ENGINE", "sqlite")  # "sqlite" or "mysql"

# SQLite (default for local dev)
SQLITE_PATH = os.path.join(os.path.dirname(__file__), "database", "greenbet.db")

# MySQL (set via environment variables on production)
MYSQL_HOST     = os.environ.get("MYSQL_HOST", "localhost")
MYSQL_USER     = os.environ.get("MYSQL_USER", "root")
MYSQL_PASSWORD = os.environ.get("MYSQL_PASSWORD", "")
MYSQL_DATABASE = os.environ.get("MYSQL_DATABASE", "greenbet")

# --- Session ---
SESSION_TYPE = "filesystem"
SESSION_PERMANENT = False
