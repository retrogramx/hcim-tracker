# HCIM Tracker - Learning Curriculum

## Overview

This curriculum is designed to take you from **zero** to building a production-ready CLI application. Each milestone builds on the previous, teaching you software engineering fundamentals through hands-on practice.

**Learning Philosophy**:
- 🎯 **Learn by doing** - Type code yourself, don't copy-paste
- 🧠 **Understand why** - Every decision has a rationale
- 🏗️ **Build real skills** - Industry best practices from day one
- 🧪 **Test everything** - QA mindset applied to development
- 📝 **Document progress** - Track your learning journey

---

## Prerequisites

- ✅ Python 3.10+ installed
- ✅ VS Code (or preferred IDE)
- ✅ Git configured
- ✅ GitHub account (for version control)
- ✅ Basic terminal familiarity

---

## Milestone 0: Documentation & Project Setup

**Status**: ✅ IN PROGRESS

### Learning Objectives
- Understand project structure best practices
- Learn Git fundamentals (init, add, commit, push)
- Set up development environment
- Create comprehensive project documentation

### Concepts Covered
- **Git**: Version control, repositories, commits
- **Project Structure**: src/ layout, separation of concerns
- **.gitignore**: Excluding files from version control
- **Documentation**: Specs, curriculum, learning logs

### Tasks
- [x] Configure Git identity
- [x] Create project directory structure
- [x] Initialize Git repository
- [x] Create .gitignore
- [x] Create PROJECT_SPEC.md
- [ ] Create CURRICULUM.md (this file)
- [ ] Create LEARNING_LOG.md
- [ ] Create CONCEPTS.md
- [ ] Create SETUP.md
- [ ] Create README.md
- [ ] Make initial commit to Git
- [ ] Create GitHub repository and push

### Deliverables
- Fully documented project structure
- Git repository initialized
- All learning materials in place
- First commit pushed to GitHub

### Estimated Duration
1-2 hours

### Exit Criteria
- All documentation files exist and are complete
- Project structure matches specification
- Git repository successfully pushed to GitHub
- You understand what each file does and why it exists

---

## Milestone 1: Database Schema & Init Command

**Status**: ⏳ PENDING

### Learning Objectives
- Understand relational database design
- Learn SQLite basics
- Write Python database code
- Create a CLI command with Typer
- Implement error handling

### Concepts Covered
- **Database Design**: Tables, primary keys, foreign keys, constraints
- **SQLite**: Lightweight database, SQL syntax
- **SQL Safety**: Parameterized queries, injection prevention
- **Typer**: Modern CLI framework, decorators, type hints
- **Error Handling**: Try/except, user-friendly messages

### Tasks
- [ ] Set up Python virtual environment
- [ ] Install dependencies (typer, tabulate, pytest)
- [ ] Create `db/schema.sql` file
- [ ] Design database schema (episodes, banks, steps, settings)
- [ ] Create `src/hcim_tracker/__init__.py`
- [ ] Create `src/hcim_tracker/db.py` (connection, init function)
- [ ] Create `src/hcim_tracker/app.py` (CLI entry point)
- [ ] Implement `hcim init` command
- [ ] Test database creation manually
- [ ] Write first unit test

### Key Files Created
```
src/hcim_tracker/
├── __init__.py
├── app.py          # CLI commands
└── db.py           # Database logic

db/
└── schema.sql      # Table definitions

tests/
└── test_db.py      # Database tests
```

### Deliverables
- Working `hcim init` command
- Database created with proper schema
- Basic error handling
- At least 1 passing test

### Code Samples You'll Write

**schema.sql**:
```sql
CREATE TABLE IF NOT EXISTS episodes (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE NOT NULL
);
```

**db.py**:
```python
import sqlite3
from pathlib import Path

def init_db(db_path: str = "hcim.db") -> None:
    """Initialize the database with schema."""
    conn = sqlite3.connect(db_path)
    # ... load and execute schema
```

**app.py**:
```python
import typer

app = typer.Typer()

@app.command()
def init():
    """Initialize the HCIM tracker database."""
    # ... call db.init_db()
```

### Estimated Duration
2-3 hours

### Exit Criteria
- `hcim init` runs without errors
- Database file created with all tables
- You understand foreign keys and constraints
- Tests pass

---

## Milestone 2: Seeding Initial Data

**Status**: ⏳ PENDING

### Learning Objectives
- Design seed data structure
- Write CRUD operations
- Handle idempotency (safe re-runs)
- Work with Python data structures

### Concepts Covered
- **CRUD**: Create, Read, Update, Delete
- **Idempotency**: Safe to run multiple times
- **Data Modeling**: Structuring related data
- **SQL INSERT**: Adding rows with relationships
- **Transactions**: Atomic database operations

### Tasks
- [ ] Create `src/hcim_tracker/models.py`
- [ ] Implement `create_episode()`, `create_bank()`, `create_step()`
- [ ] Design Bank 1 seed data (8 steps from B0aty guide)
- [ ] Implement `hcim seed bank1` command
- [ ] Add duplicate detection (idempotency)
- [ ] Implement `hcim list` command with basic output
- [ ] Write tests for seeding

### Key Functions You'll Write
```python
def create_episode(conn, name: str) -> int:
    """Create episode, return ID."""

def create_bank(conn, episode_id: int, number: int) -> int:
    """Create bank under episode, return ID."""

def create_step(conn, bank_id: int, title: str, **kwargs) -> int:
    """Create step with optional metadata."""
```

### Deliverables
- `hcim seed bank1` populates database
- `hcim list` shows all steps in a table
- Re-running seed doesn't create duplicates
- Tests verify data integrity

### Estimated Duration
2-3 hours

### Exit Criteria
- 8 steps successfully seeded for Bank 1
- List command shows formatted table
- Seed command is idempotent
- Tests cover seeding logic

---

## Milestone 3: Status Transitions & Notes

**Status**: ⏳ PENDING

### Learning Objectives
- Implement state machines
- Work with timestamps
- Update database records
- Validate user input

### Concepts Covered
- **State Machines**: Valid status transitions
- **Timestamps**: ISO 8601, UTC, Python datetime
- **UPDATE Queries**: Modifying existing rows
- **Input Validation**: Enum checking, ID existence
- **User Feedback**: Clear success/error messages

### Tasks
- [ ] Implement `hcim start <step_id>` command
- [ ] Implement `hcim done <step_id>` command
- [ ] Implement `hcim note <step_id> "<text>"` command
- [ ] Add timestamp handling (created_at, completed_at)
- [ ] Validate status transitions
- [ ] Implement `hcim show <step_id>` for detail view
- [ ] Write tests for all transitions

### Status Flow
```
not_started → in_progress → done
     ↓              ↓
  (can start)   (can complete)
```

### Key Functions
```python
def update_status(conn, step_id: int, status: str) -> None:
    """Update step status with validation."""

def add_note(conn, step_id: int, note: str) -> None:
    """Append timestamped note to step."""

def get_step(conn, step_id: int) -> dict:
    """Retrieve full step details."""
```

### Deliverables
- Working start/done/note commands
- Proper timestamp handling
- Validation prevents invalid transitions
- Detailed step view

### Estimated Duration
2-3 hours

### Exit Criteria
- Can mark steps in progress and done
- Timestamps are accurate
- Notes append with timestamps
- Tests verify state transitions

---

## Milestone 4: Filtering & Progress Reports

**Status**: ⏳ PENDING

### Learning Objectives
- Build dynamic SQL queries
- Aggregate data
- Format output for humans
- Implement filters

### Concepts Covered
- **Dynamic SQL**: Building queries based on parameters
- **WHERE Clauses**: Filtering with conditions
- **Aggregation**: COUNT, GROUP BY
- **Percentage Calculations**: Progress metrics
- **Tabulate**: Pretty table formatting

### Tasks
- [ ] Add filters to `hcim list` (--episode, --bank, --status)
- [ ] Implement `hcim progress` command
- [ ] Calculate completion percentages
- [ ] Show breakdown by status
- [ ] Handle empty results gracefully
- [ ] Write tests for filters

### Query Building Example
```python
def list_steps(conn, episode=None, bank=None, status=None):
    """List steps with optional filters."""
    query = "SELECT * FROM steps WHERE 1=1"
    params = []

    if bank:
        query += " AND bank_id = ?"
        params.append(bank)
    # ... build query dynamically
```

### Deliverables
- Filtered list views
- Progress report with percentages
- Clean table output
- Tests for filter combinations

### Estimated Duration
2-3 hours

### Exit Criteria
- All filters work correctly
- Progress shows accurate percentages
- Empty results have clear messages
- Tests cover filter edge cases

---

## Milestone 5: Current/Next Step Logic

**Status**: ⏳ PENDING

### Learning Objectives
- Implement workflow helpers
- Use settings/configuration
- Write complex queries
- Design user-friendly UX

### Concepts Covered
- **Settings Table**: Persistent configuration
- **Query Ordering**: ORDER BY, LIMIT
- **Fallback Logic**: If/else chains for smart defaults
- **UX Design**: Reducing user friction

### Tasks
- [ ] Implement `hcim set-bank <number>` command
- [ ] Implement `hcim current` command (show next step)
- [ ] Implement `hcim next start` command
- [ ] Implement `hcim next done` command
- [ ] Store current bank in settings table
- [ ] Handle "all complete" scenario
- [ ] Write tests for workflow

### Current Step Logic
```python
def get_current_step(conn, bank_id: int):
    """Get next step to work on."""
    # 1. First not_started step
    # 2. If none, first in_progress step
    # 3. If none, return None (all complete)
```

### Deliverables
- Smart "current step" detection
- Quick start/done commands
- Settings persistence
- Tests verify logic flow

### Estimated Duration
2-3 hours

### Exit Criteria
- Current/next commands work intuitively
- Settings persist across runs
- Edge cases handled (empty bank, all done)
- Tests cover workflow scenarios

---

## Milestone 6: Comprehensive Testing

**Status**: ⏳ PENDING

### Learning Objectives
- Write thorough test suites
- Use pytest fixtures
- Test edge cases
- Measure code coverage

### Concepts Covered
- **pytest**: Test framework, assertions, fixtures
- **Test Isolation**: Temp databases, cleanup
- **Edge Cases**: Empty data, invalid input, boundaries
- **Coverage**: Measuring how much code is tested
- **Mocking**: Isolating units of code

### Tasks
- [ ] Organize tests by module
- [ ] Create fixtures for temp database
- [ ] Write tests for all CLI commands
- [ ] Test error conditions
- [ ] Test edge cases (empty DB, invalid IDs)
- [ ] Run coverage report (aim for >80%)
- [ ] Document testing strategy

### Test Structure
```python
import pytest

@pytest.fixture
def temp_db():
    """Provide a temporary database for tests."""
    # Setup
    db = create_temp_db()
    yield db
    # Teardown
    cleanup(db)

def test_init_creates_tables(temp_db):
    """Test that init command creates all tables."""
    init_db(temp_db)
    tables = get_tables(temp_db)
    assert "episodes" in tables
    # ...
```

### Deliverables
- Comprehensive test suite
- >80% code coverage
- All edge cases tested
- CI-ready tests

### Estimated Duration
3-4 hours

### Exit Criteria
- All tests pass
- Coverage >80%
- Edge cases covered
- You understand testing best practices

---

## Milestone 7: Packaging & Distribution

**Status**: ⏳ PENDING

### Learning Objectives
- Package Python projects
- Create installable distributions
- Write user documentation
- Prepare for release

### Concepts Covered
- **pyproject.toml**: Modern Python packaging
- **Entry Points**: Console scripts
- **Editable Install**: Development mode
- **README**: User-facing documentation
- **Versioning**: Semantic versioning

### Tasks
- [ ] Create `pyproject.toml` with metadata
- [ ] Define entry point for `hcim` command
- [ ] Test editable install (`pip install -e .`)
- [ ] Write comprehensive README.md
- [ ] Add usage examples
- [ ] Create requirements.txt
- [ ] Test installation process
- [ ] (Optional) Build with PyInstaller

### pyproject.toml Example
```toml
[project]
name = "hcim-tracker"
version = "0.1.0"
description = "CLI tracker for B0aty HCIM Guide"
authors = [{name = "retrogramx"}]
dependencies = ["typer", "tabulate"]

[project.scripts]
hcim = "hcim_tracker.app:app"
```

### Deliverables
- Installable package
- Working `hcim` command globally
- Complete README
- Ready for GitHub release

### Estimated Duration
2-3 hours

### Exit Criteria
- `pip install -e .` works
- `hcim` command available globally
- README explains installation and usage
- Project is ready to share

---

## Learning Resources

### Python
- [Python Official Docs](https://docs.python.org/3/)
- [Real Python](https://realpython.com/)
- [PEP 8 Style Guide](https://pep8.org/)

### SQLite
- [SQLite Tutorial](https://www.sqlitetutorial.net/)
- [SQL Cheat Sheet](https://www.sqltutorial.org/sql-cheat-sheet/)

### Typer
- [Typer Documentation](https://typer.tiangolo.com/)

### pytest
- [pytest Documentation](https://docs.pytest.org/)

### Git
- [Pro Git Book](https://git-scm.com/book/en/v2)
- [Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)

---

## Progress Tracking

Update this section as you complete milestones:

- [x] **M0**: Documentation & Setup - Completed: [DATE]
- [ ] **M1**: Schema & Init - Completed: ___
- [ ] **M2**: Seeding - Completed: ___
- [ ] **M3**: Status Transitions - Completed: ___
- [ ] **M4**: Filtering - Completed: ___
- [ ] **M5**: Current/Next - Completed: ___
- [ ] **M6**: Testing - Completed: ___
- [ ] **M7**: Packaging - Completed: ___

---

## Next Steps After Completion

Once you've completed all milestones, consider:

1. **Add more banks** - Seed Episode 2, Bank 28 and beyond
2. **Build a TUI** - Use Textual or Rich for a terminal UI
3. **Add export** - Export progress to CSV/Markdown
4. **Web dashboard** - Build a Flask/FastAPI frontend
5. **Share on GitHub** - Polish and showcase your work

---

**Remember**: This is your learning journey. Take breaks, ask questions, and celebrate small wins. Every line of code you write makes you a better developer!

🚀 **Let's build!**
