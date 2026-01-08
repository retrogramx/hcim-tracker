"""
Database layer for HCIM Tracker.

Handles SQLite connections, schema initialization, and low-level database operations.
"""

import sqlite3
from pathlib import Path
from typing import Optional


# Default database path
DEFAULT_DB_PATH = "hcim.db"


def get_connection(db_path: str = DEFAULT_DB_PATH) -> sqlite3.Connection:
    """
    Create and return a database connection.

    Args:
        db_path: Path to SQLite database file

    Returns:
        SQLite connection object

    Note:
        Enables foreign keys and row factory for dict-like access
    """
    conn = sqlite3.connect(db_path)

    # Enable foreign key constraints (required for CASCADE deletes)
    conn.execute("PRAGMA foreign_keys = ON")

    # Return rows as dict-like objects instead of tuples
    conn.row_factory = sqlite3.Row

    return conn


def init_db(db_path: str = DEFAULT_DB_PATH) -> None:
    """
    Initialize the database with schema.

    Creates all tables, indexes, and constraints from schema.sql.
    Safe to run multiple times (uses CREATE TABLE IF NOT EXISTS).

    Args:
        db_path: Path to SQLite database file

    Raises:
        FileNotFoundError: If schema.sql file doesn't exist
        sqlite3.Error: If database initialization fails
    """
    # Find schema.sql relative to this file
    # db.py is in src/hcim_tracker/
    # schema.sql is in db/
    # So we go up 2 levels, then into db/
    current_dir = Path(__file__).parent  # src/hcim_tracker/
    project_root = current_dir.parent.parent  # hcim-tracker/
    schema_path = project_root / "db" / "schema.sql"

    # Verify schema file exists
    if not schema_path.exists():
        raise FileNotFoundError(
            f"Schema file not found at: {schema_path}\n"
            f"Expected location: db/schema.sql in project root"
        )

    # Read schema SQL
    with open(schema_path, "r") as f:
        schema_sql = f.read()

    # Execute schema
    conn = get_connection(db_path)
    try:
        conn.executescript(schema_sql)
        conn.commit()
    except sqlite3.Error as e:
        conn.rollback()
        raise sqlite3.Error(f"Failed to initialize database: {e}")
    finally:
        conn.close()


def db_exists(db_path: str = DEFAULT_DB_PATH) -> bool:
    """
    Check if database file exists.

    Args:
        db_path: Path to SQLite database file

    Returns:
        True if database file exists, False otherwise
    """
    return Path(db_path).exists()
