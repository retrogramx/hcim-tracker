"""
Unit tests for database layer.

Tests database initialization, connections, and schema creation.
"""

import sqlite3
import tempfile
from pathlib import Path

import pytest

from hcim_tracker import db


@pytest.fixture
def temp_db_path():
    """
    Provide a temporary database path for testing.

    Creates a unique temporary file path that's automatically cleaned up
    after the test completes.

    Yields:
        str: Path to temporary database file
    """
    # Create temporary file
    temp_file = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
    temp_path = temp_file.name
    temp_file.close()

    # Provide path to test
    yield temp_path

    # Cleanup after test
    Path(temp_path).unlink(missing_ok=True)


def test_init_db_creates_tables(temp_db_path):
    """
    Test that init_db creates all required tables.

    Verifies:
    - Database file is created
    - All 4 tables exist (episodes, banks, steps, settings)
    """
    # Initialize database
    db.init_db(temp_db_path)

    # Verify file exists
    assert Path(temp_db_path).exists(), "Database file should exist"

    # Connect and check tables
    conn = sqlite3.connect(temp_db_path)
    cursor = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
    )
    tables = [row[0] for row in cursor.fetchall()]
    conn.close()

    # Assert all required tables exist (may include sqlite_sequence for AUTOINCREMENT)
    expected_tables = ["banks", "episodes", "settings", "steps"]
    for table in expected_tables:
        assert table in tables, f"Table '{table}' should exist in database"


def test_init_db_creates_indexes(temp_db_path):
    """
    Test that init_db creates performance indexes.

    Verifies that indexes are created for frequently queried columns.
    """
    db.init_db(temp_db_path)

    conn = sqlite3.connect(temp_db_path)
    cursor = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='index' ORDER BY name"
    )
    indexes = [row[0] for row in cursor.fetchall()]
    conn.close()

    # Check that our custom indexes exist
    expected_indexes = [
        "idx_banks_episode_id",
        "idx_steps_bank_id",
        "idx_steps_completed_at",
        "idx_steps_status",
    ]

    for index in expected_indexes:
        assert index in indexes, f"Index {index} should exist"


def test_init_db_is_idempotent(temp_db_path):
    """
    Test that running init_db multiple times is safe.

    Verifies that re-running init_db doesn't cause errors or data loss.
    """
    # Initialize once
    db.init_db(temp_db_path)

    # Initialize again (should not error)
    db.init_db(temp_db_path)

    # Database should still be valid
    conn = sqlite3.connect(temp_db_path)
    cursor = conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    conn.close()

    # Check that all our tables still exist (may include sqlite_sequence)
    expected_tables = ["banks", "episodes", "settings", "steps"]
    for table in expected_tables:
        assert table in tables, f"Table '{table}' should still exist after re-init"


def test_get_connection_enables_foreign_keys(temp_db_path):
    """
    Test that connections have foreign keys enabled.

    SQLite requires explicit enabling of foreign key constraints.
    """
    db.init_db(temp_db_path)
    conn = db.get_connection(temp_db_path)

    # Check foreign keys are enabled
    cursor = conn.execute("PRAGMA foreign_keys")
    fk_enabled = cursor.fetchone()[0]
    conn.close()

    assert fk_enabled == 1, "Foreign keys should be enabled"


def test_get_connection_returns_dict_rows(temp_db_path):
    """
    Test that connections return dict-like rows instead of tuples.

    This makes accessing data much more readable: row['name'] vs row[0]
    """
    db.init_db(temp_db_path)
    conn = db.get_connection(temp_db_path)

    # Insert test data
    conn.execute("INSERT INTO episodes (name) VALUES (?)", ("Test Episode",))
    conn.commit()

    # Query and check row type
    cursor = conn.execute("SELECT id, name FROM episodes")
    row = cursor.fetchone()
    conn.close()

    # Should be able to access by name
    assert row["name"] == "Test Episode"
    assert row["id"] == 1


def test_db_exists_returns_false_for_nonexistent_db():
    """
    Test that db_exists correctly identifies missing databases.
    """
    fake_path = "/tmp/definitely_does_not_exist_12345.db"
    assert not db.db_exists(fake_path), "Should return False for non-existent DB"


def test_db_exists_returns_true_for_existing_db(temp_db_path):
    """
    Test that db_exists correctly identifies existing databases.
    """
    db.init_db(temp_db_path)
    assert db.db_exists(temp_db_path), "Should return True for existing DB"


def test_episodes_table_schema(temp_db_path):
    """
    Test that episodes table has correct columns and constraints.
    """
    db.init_db(temp_db_path)
    conn = sqlite3.connect(temp_db_path)

    cursor = conn.execute("PRAGMA table_info(episodes)")
    columns = {row[1]: row[2] for row in cursor.fetchall()}  # name: type
    conn.close()

    assert "id" in columns, "Should have id column"
    assert "name" in columns, "Should have name column"
    assert columns["id"] == "INTEGER", "id should be INTEGER"
    assert columns["name"] == "TEXT", "name should be TEXT"


def test_steps_table_has_status_check_constraint(temp_db_path):
    """
    Test that steps table enforces valid status values.

    Should only allow: not_started, in_progress, done
    """
    db.init_db(temp_db_path)
    conn = db.get_connection(temp_db_path)

    # Create test episode and bank
    conn.execute("INSERT INTO episodes (name) VALUES (?)", ("Test Episode",))
    conn.execute("INSERT INTO banks (episode_id, number) VALUES (?, ?)", (1, 1))
    conn.commit()

    # Valid status should work
    conn.execute(
        "INSERT INTO steps (bank_id, title, status) VALUES (?, ?, ?)",
        (1, "Test Step", "in_progress")
    )
    conn.commit()

    # Invalid status should fail
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute(
            "INSERT INTO steps (bank_id, title, status) VALUES (?, ?, ?)",
            (1, "Bad Step", "invalid_status")
        )
        conn.commit()

    conn.close()
