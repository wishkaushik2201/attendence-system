# config.py
import os
from pathlib import Path

"""
MySQL-only configuration.

This file builds the SQLALCHEMY_DATABASE_URI from environment variables.
It intentionally does not provide a SQLite fallback — the app expects
MySQL to be available in the environment.

Environment variables used:
 - DATABASE_URL (optional) — if set, used verbatim
 - MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST, MYSQL_PORT, MYSQL_DB
"""

# Use DATABASE_URL if provided (production-style), otherwise build a MySQL URI
DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL:
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
else:
    # Read MySQL pieces from environment; useful for local dev or containers.
    MYSQL_USER = os.getenv("MYSQL_USER", "root")
    MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "")
    MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
    MYSQL_PORT = os.getenv("MYSQL_PORT", "3306")
    MYSQL_DB = os.getenv("MYSQL_DB", "attendance_db")

    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"
    )

SQLALCHEMY_TRACK_MODIFICATIONS = True
DEBUG = True
