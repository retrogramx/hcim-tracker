# Warp AI - Project Context & Rules

## Project Overview

**Name**: HCIM Tracker
**Purpose**: CLI application to track progress through B0aty's HCIM Guide V3 for Old School RuneScape
**Tech Stack**: Python 3.10+, SQLite, Typer CLI, pytest
**Developer**: retrogramx (Learning project - QA Engineer → Software Developer)

---

## Project Structure

```
hcim-tracker/
├── docs/              # Documentation and learning materials
├── src/
│   └── hcim_tracker/  # Main Python package (note: underscore, not hyphen)
├── tests/             # pytest test files
└── hcim.db            # SQLite database (generated, not committed)
```

**Key Convention**:
- Project name: `hcim-tracker` (GitHub, pip)
- Package name: `hcim_tracker` (Python imports)

---

## Coding Conventions

### Python Style
- **PEP 8** compliance (standard Python style guide)
- **Type hints** on all function signatures (we're learning modern Python)
- **Docstrings** for all public functions (Google style)
- **4 spaces** for indentation (Python standard, not tabs)

### Naming Conventions
- `snake_case` for functions, variables, files
- `PascalCase` for classes
- `UPPER_SNAKE_CASE` for constants
- Private functions: prefix with `_`

### Example:
```python
from typing import Optional

MAX_RETRIES = 3  # Constant

class StepTracker:  # Class
    """Tracks progress of HCIM guide steps."""

    def get_current_step(self, bank_id: int) -> Optional[dict]:
        """
        Retrieves the current step for a given bank.

        Args:
            bank_id: The bank ID to query

        Returns:
            Step dictionary or None if no steps pending
        """
        return self._query_step(bank_id)  # Private method
```

---

## Architecture Pattern

**Layered Architecture** (separation of concerns):

1. **CLI Layer** (`app.py`)
   - Command definitions (Typer)
   - User input/output formatting
   - Calls service layer

2. **Service Layer** (`services.py` - future)
   - Business logic
   - Orchestrates operations
   - Calls persistence layer

3. **Persistence Layer** (`db.py`)
   - Database connections
   - SQL queries
   - Schema management

4. **Models Layer** (`models.py`)
   - Data structures
   - CRUD operations
   - Validation

**Why this matters**: Each layer has ONE job. CLI doesn't know about SQL. DB doesn't know about user output.

---

## Database Conventions

- **SQLite** file: `hcim.db` (auto-generated)
- **Schema version tracking** in `settings` table
- **Parameterized queries** ALWAYS (prevents SQL injection)
- **ISO 8601** timestamps in UTC (e.g., `2025-12-29T10:30:00Z`)
- **Foreign keys enabled** with CASCADE deletes

### Status Enum
```python
VALID_STATUSES = ["not_started", "in_progress", "done"]
```

---

## Git Workflow

### Branch Strategy
- `main` branch = stable, working code
- Feature branches: `feature/milestone-X` or `feature/description`
- Never commit broken code to `main`

### Commit Messages (Conventional Commits)
```
<type>: <description>

[optional body]
```

**Types**:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation only
- `test:` Adding tests
- `refactor:` Code change without feature/fix
- `chore:` Maintenance (dependencies, config)

**Examples**:
```
feat: add CLI init command with schema creation
fix: handle missing database file gracefully
docs: add architecture overview to WARP.md
test: add unit tests for status transitions
```

### Commit Frequency
- **Milestone completion** (M1, M2, etc.)
- **Significant feature completion**
- **Before making breaking changes** (safety checkpoint)
- **End of learning session** (progress save)

---

## Testing Strategy

- **pytest** for all tests
- **Test file naming**: `test_*.py` (pytest convention)
- **Test function naming**: `test_<function>_<scenario>`
- **Use fixtures** for database setup/teardown
- **Temporary DB** for tests (don't pollute main DB)

### Example:
```python
def test_create_step_success(temp_db):
    """Test creating a step with valid data."""
    step = create_step(temp_db, title="Test Step", bank_id=1)
    assert step["status"] == "not_started"
```

---

## Common Commands

### Development Setup
```bash
# Create virtual environment
python3 -m venv venv

# Activate (macOS/Linux)
source venv/bin/activate

# Install in editable mode
pip install -e .

# Run CLI
hcim --help
```

### Testing
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=hcim_tracker

# Run specific test file
pytest tests/test_tracker.py

# Run specific test
pytest tests/test_tracker.py::test_init_db
```

### Git Commands
```bash
# Check status
git status

# Stage all changes
git add .

# Commit with message
git commit -m "feat: description"

# Push to GitHub
git push origin main

# Create feature branch
git checkout -b feature/milestone-2
```

---

## Dependencies

**Core**:
- `typer` - CLI framework (modern, type-hint based)
- `tabulate` - Pretty table output
- `sqlite3` - Built-in Python (no install needed)

**Dev**:
- `pytest` - Testing framework
- `pytest-cov` - Coverage reporting

**Why Typer over Click?**
- Modern Python (uses type hints)
- Less boilerplate
- Auto-generated help text
- Better IDE support

---

## Learning Approach

This is a **teaching project** with these principles:

1. **Start from zero** - Assume no prior knowledge
2. **Explain why** - Every decision has a rationale
3. **Best practices** - Industry standards from day one
4. **Hands-on** - Type code yourself, don't copy-paste blindly
5. **Mistakes welcome** - We'll debug together
6. **Milestone commits** - Track progress at each stage

---

## AI Assistant Guidelines

When Warp AI makes suggestions:

### ✅ Preferred:
- Commands that match our conventions
- Explanations of what a command does
- Safer alternatives if I'm about to do something destructive

### ❌ Avoid suggesting:
- Force pushes to `main` without warning
- Committing `hcim.db` (should be in `.gitignore`)
- Installing packages globally (use venv)
- Running tests without virtual environment active

---

## Project Status

**Current Milestone**: M0 - Documentation Phase
**Next Milestone**: M1 - Schema + Init Command

**Learning Goals**:
- Understand project structure
- Learn Git workflow
- Master Python packaging
- Write testable code
- Use type hints effectively

---

## Quick Reference

| Task | Command |
|------|---------|
| Activate venv | `source venv/bin/activate` |
| Run app | `hcim <command>` |
| Run tests | `pytest` |
| Check Git status | `git status` |
| Stage changes | `git add .` |
| Commit | `git commit -m "type: message"` |
| Push | `git push origin main` |

---

**Last Updated**: 2025-12-29
**Maintained By**: retrogramx
