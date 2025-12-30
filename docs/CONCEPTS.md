# Concepts Glossary

## Purpose

This is your growing reference guide. As you learn new concepts, add them here in **your own words**. This acts like a textbook appendix - a quick lookup when you need to refresh your memory.

**How to use**: After learning something new, write a definition and example. Teaching concepts back (even to yourself) solidifies understanding.

---

## Table of Contents

- [Version Control (Git)](#version-control-git)
- [Python Concepts](#python-concepts)
- [Database Concepts](#database-concepts)
- [CLI Development](#cli-development)
- [Testing](#testing)
- [Software Architecture](#software-architecture)
- [Packaging & Distribution](#packaging--distribution)

---

## Version Control (Git)

### Repository (Repo)
A project folder tracked by Git. Contains all your code, history, and configuration.

**Example**: `hcim-tracker/` is our repository.

---

### Commit
A "snapshot" of your project at a specific point in time. Like a save point in a video game.

**Example**:
```bash
git commit -m "feat: add database schema"
```

---

### Staging Area (Index)
A holding area for changes before you commit them. Lets you group related changes together.

**Commands**:
- `git add file.py` - Add specific file
- `git add .` - Add all changes

---

### .gitignore
A special file that tells Git which files/folders to ignore. Prevents tracking generated files, user data, and environment-specific files.

**Example**:
```gitignore
*.db        # Ignore database files
venv/       # Ignore virtual environment
__pycache__/ # Ignore Python cache
```

---

### Branch
An independent line of development. Like a parallel universe for your code where you can experiment without affecting the main codebase.

**Example**:
```bash
git checkout -b feature/new-command  # Create and switch to new branch
```

---

### Remote
A version of your repository hosted elsewhere (like GitHub). Allows backup and collaboration.

**Commands**:
```bash
git remote add origin https://github.com/user/repo.git  # Connect to GitHub
git push origin main  # Upload changes
```

---

## Python Concepts

### Virtual Environment (venv)
An isolated Python environment for your project. Keeps dependencies separate from your system Python.

**Why it matters**: Prevents version conflicts between projects.

**Commands**:
```bash
python3 -m venv venv      # Create
source venv/bin/activate  # Activate (macOS/Linux)
```

---

### Package
A directory with Python modules and an `__init__.py` file. Makes code importable.

**Example**:
```
hcim_tracker/          # Package
├── __init__.py        # Makes it a package
├── app.py
└── db.py
```

**Import**:
```python
from hcim_tracker import app
```

---

### Module
A single Python file with code. Can be imported into other files.

**Example**: `db.py` is a module.

---

### Type Hints
Annotations that specify what type a variable/parameter/return value should be. Helps catch bugs and improves IDE support.

**Example**:
```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

---

### Decorator
A function that modifies another function. Uses `@` syntax.

**Example**:
```python
@app.command()  # Typer decorator that registers a CLI command
def init():
    pass
```

---

### Docstring
A string literal that documents a function, class, or module. First thing after the definition.

**Example**:
```python
def init_db(path: str):
    """
    Initialize the database with schema.

    Args:
        path: Path to database file
    """
    pass
```

---

## Database Concepts

### Database
An organized collection of data. We use SQLite, a file-based database.

**File**: `hcim.db`

---

### Table
A structured collection of data, like a spreadsheet. Has columns (fields) and rows (records).

**Example**:
```sql
episodes table:
+----+------------+
| id | name       |
+----+------------+
|  1 | Episode 1  |
+----+------------+
```

---

### Schema
The structure/blueprint of a database. Defines tables, columns, types, and constraints.

**Example**:
```sql
CREATE TABLE episodes (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE NOT NULL
);
```

---

### Primary Key (PK)
A column that uniquely identifies each row. Usually named `id`.

**Example**: In `episodes`, `id` is the primary key. No two episodes can have the same ID.

---

### Foreign Key (FK)
A column that references a primary key in another table. Creates relationships between tables.

**Example**:
```sql
CREATE TABLE banks (
    id INTEGER PRIMARY KEY,
    episode_id INTEGER,  -- Foreign key
    FOREIGN KEY (episode_id) REFERENCES episodes(id)
);
```

This means each bank belongs to an episode.

---

### CRUD
**C**reate, **R**ead, **U**pdate, **D**elete - the four basic database operations.

**SQL Examples**:
- Create: `INSERT INTO episodes (name) VALUES ('Episode 1')`
- Read: `SELECT * FROM episodes WHERE id = 1`
- Update: `UPDATE steps SET status = 'done' WHERE id = 5`
- Delete: `DELETE FROM episodes WHERE id = 1`

---

### Parameterized Query
A SQL query with placeholders (`?`) instead of directly inserting values. **Prevents SQL injection**.

**Bad (vulnerable)**:
```python
query = f"SELECT * FROM users WHERE name = '{user_input}'"  # NEVER DO THIS
```

**Good (safe)**:
```python
query = "SELECT * FROM users WHERE name = ?"
cursor.execute(query, (user_input,))
```

---

### Transaction
A group of SQL operations that either all succeed or all fail. Ensures data consistency.

**Example**:
```python
conn.execute("BEGIN")
try:
    # Multiple operations
    conn.execute("INSERT INTO episodes ...")
    conn.execute("INSERT INTO banks ...")
    conn.commit()  # Save changes
except:
    conn.rollback()  # Undo everything
```

---

## CLI Development

### CLI (Command-Line Interface)
A text-based interface for interacting with a program. Users type commands to perform actions.

**Example**: `hcim init`, `git status`, `pytest`

---

### Typer
A Python library for building CLI applications using type hints and decorators.

**Example**:
```python
import typer
app = typer.Typer()

@app.command()
def hello(name: str):
    typer.echo(f"Hello, {name}!")

if __name__ == "__main__":
    app()
```

**Usage**: `python app.py hello Adrian`

---

### Entry Point
A command that's available system-wide after installing a package.

**Configuration** (in pyproject.toml):
```toml
[project.scripts]
hcim = "hcim_tracker.app:app"
```

**Result**: Can run `hcim` from anywhere in terminal.

---

## Testing

### Unit Test
A test that verifies a single function or component in isolation.

**Example**:
```python
def test_add():
    assert add(2, 3) == 5
```

---

### pytest
A Python testing framework. Finds functions starting with `test_` and runs them.

**Commands**:
```bash
pytest                  # Run all tests
pytest test_db.py       # Run specific file
pytest -v               # Verbose output
```

---

### Fixture
A function that provides test data or setup. Reusable across tests.

**Example**:
```python
@pytest.fixture
def temp_db():
    db = create_database()
    yield db  # Test runs here
    cleanup(db)  # Cleanup after test
```

---

### Coverage
Percentage of your code executed by tests. Helps identify untested code.

**Command**:
```bash
pytest --cov=hcim_tracker
```

**Goal**: Aim for >80% coverage.

---

### Assertion
A statement that checks if something is true. Tests use assertions to verify behavior.

**Examples**:
```python
assert result == expected
assert len(items) > 0
assert "error" not in output
```

---

## Software Architecture

### Separation of Concerns
Each part of your code should have ONE job. Don't mix responsibilities.

**Example**:
- CLI layer: Handle user input/output
- Service layer: Business logic
- Database layer: Data storage

---

### Layered Architecture
Organize code into layers, where each layer only talks to the layer below it.

**Our Layers**:
```
CLI (app.py)
    ↓
Service (operations)
    ↓
Persistence (db.py)
    ↓
Database (SQLite)
```

---

### DRY (Don't Repeat Yourself)
Don't write the same code multiple times. Extract it into a function.

**Bad**:
```python
print("Hello, John!")
print("Hello, Jane!")
```

**Good**:
```python
def greet(name):
    print(f"Hello, {name}!")

greet("John")
greet("Jane")
```

---

### Idempotency
An operation that can be run multiple times with the same result. Safe to repeat.

**Example**: `hcim seed bank1` should not create duplicate data if run twice.

---

## Packaging & Distribution

### pyproject.toml
Modern Python project configuration file. Defines metadata, dependencies, and build settings.

**Example**:
```toml
[project]
name = "hcim-tracker"
version = "0.1.0"
dependencies = ["typer", "tabulate"]
```

---

### Editable Install
Install a package in development mode. Changes to source code are immediately available without reinstalling.

**Command**:
```bash
pip install -e .
```

**Use case**: While developing, you can edit code and test immediately.

---

### Requirements File
A list of dependencies for a project. Used by `pip install`.

**Example** (requirements.txt):
```
typer>=0.9.0
tabulate>=0.9.0
pytest>=7.0.0
```

**Install**:
```bash
pip install -r requirements.txt
```

---

### Semantic Versioning
Version numbering scheme: `MAJOR.MINOR.PATCH`

- **MAJOR**: Breaking changes (1.0.0 → 2.0.0)
- **MINOR**: New features, backward compatible (1.0.0 → 1.1.0)
- **PATCH**: Bug fixes (1.0.0 → 1.0.1)

**Example**: `0.1.0` = first minor version, not production-ready yet

---

## Conventions & Best Practices

### PEP 8
Python's official style guide. Defines naming, spacing, and formatting rules.

**Key rules**:
- 4 spaces for indentation
- `snake_case` for functions/variables
- `PascalCase` for classes
- Lines ≤ 79 characters (flexible to ~100)

---

### Conventional Commits
A standard format for commit messages.

**Format**: `<type>: <description>`

**Types**:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation
- `test:` - Tests
- `refactor:` - Code restructuring
- `chore:` - Maintenance

**Example**: `feat: add progress command with percentages`

---

## Quick Reference

| Term | One-Line Definition |
|------|---------------------|
| Repository | A project tracked by Git |
| Commit | A snapshot of your code at a point in time |
| Virtual Environment | Isolated Python environment for a project |
| Package | A folder with `__init__.py` that can be imported |
| Primary Key | Unique identifier for a database row |
| Foreign Key | Column that references another table's primary key |
| CRUD | Create, Read, Update, Delete |
| CLI | Command-line interface |
| Fixture | Reusable test setup function |
| Idempotent | Safe to run multiple times |

---

## Adding New Concepts

When you learn something new, add it here using this template:

```markdown
### Concept Name
Brief definition in your own words.

**Example**:
[Code or usage example]

**Why it matters**: [Context/use case]
```

---

**Last Updated**: 2025-12-29
**Keep this updated as you learn!** 📚
