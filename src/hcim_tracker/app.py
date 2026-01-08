"""
CLI application for HCIM Tracker.

Provides commands for tracking progress through B0aty's HCIM Guide V3.
"""

import typer
from pathlib import Path
from typing import Optional

from . import db


# Create Typer app instance
app = typer.Typer(
    name="hcim",
    help="CLI progress tracker for B0aty's HCIM Guide V3",
    add_completion=False,  # Disable shell completion for now
)


@app.command()
def init(
    db_path: str = typer.Option(
        db.DEFAULT_DB_PATH,
        "--db",
        "-d",
        help="Path to database file"
    ),
    force: bool = typer.Option(
        False,
        "--force",
        "-f",
        help="Reinitialize even if database exists"
    )
):
    """
    Initialize the HCIM tracker database.

    Creates a new SQLite database with all required tables and indexes.
    Safe to run multiple times (unless --force is used).

    Examples:
        hcim init                    # Create hcim.db
        hcim init --db custom.db     # Create custom.db
        hcim init --force            # Recreate existing database
    """
    # Check if database already exists
    if db.db_exists(db_path) and not force:
        typer.echo(
            f"❌ Database already exists at: {db_path}\n"
            f"   Use --force to reinitialize (WARNING: destroys all data)"
        )
        raise typer.Exit(code=1)

    # Warn if forcing reinit
    if force and db.db_exists(db_path):
        typer.echo(f"⚠️  Recreating database at: {db_path} (all data will be lost)")
        # Delete existing database
        Path(db_path).unlink()

    # Initialize database
    try:
        db.init_db(db_path)
        typer.echo(f"✅ Database initialized successfully at: {db_path}")
        typer.echo("\n📝 Next steps:")
        typer.echo("   1. Run: hcim seed bank1")
        typer.echo("   2. Run: hcim list --bank 1")
    except FileNotFoundError as e:
        typer.echo(f"❌ Error: {e}", err=True)
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"❌ Failed to initialize database: {e}", err=True)
        raise typer.Exit(code=1)


# Entry point for the CLI
if __name__ == "__main__":
    app()
