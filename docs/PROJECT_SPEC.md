# Project Specification: HCIM Guide Progress Tracker (CLI)

## 1. Overview

Build a lightweight command-line application to track personal progress through the B0aty HCIM Guide V3 for Old School RuneScape. The app will store Episodes, Banks, and Steps (tasks) with status, notes, and simple metadata. It will start with Episode 1, Bank 1 and be extensible to later banks. The tool runs alongside the RuneLite client.

## 2. Objectives

Provide a fast local CLI to:
- Create/list/filter steps by Episode/Bank/Status
- Mark steps In Progress/Done; append notes
- Show simple progress summaries per Bank/Episode
- Persist data locally in SQLite
- Ship a clean, installable package with basic tests and documentation

## 3. Scope

### In-scope:
- Python 3 CLI using Typer
- SQLite storage with a normalized schema
- Seed content for Episode 1, Bank 1 (initial) and Episode 2, Bank 28 (reference)
- Filters and summaries
- Minimal settings to select current Episode/Bank
- Unit tests for core CRUD and reporting
- Packaging (pip-installable) and optional single-file build

### Out of scope:
- Direct game integration/automation
- GUI or web UI (future extension)
- Multi-user or sync/cloud

## 4. Constraints

- Offline, single-user
- Minimal dependencies; no external services
- Cross-platform (Windows/macOS/Linux)
- Clear error handling; safe writes; parameterized SQL

## 5. Tech Stack

- **Language**: Python 3.10+
- **CLI**: Typer
- **DB**: SQLite via Python's sqlite3
- **Output formatting**: tabulate
- **Tests**: pytest
- **Packaging**: setuptools or hatch/poetry

## 6. Architecture

Layered structure:
- **CLI** (commands, argument parsing, human-readable output)
- **Service layer** (operations: seeding, filters, status transitions)
- **Persistence layer** (SQLite CRUD, schema init)
- **Data model** (Episodes, Banks, Steps, Settings)

## 7. Data Model (Schema)

### episodes
- `id` INTEGER PRIMARY KEY
- `name` TEXT UNIQUE NOT NULL (e.g., "Episode 1")

### banks
- `id` INTEGER PRIMARY KEY
- `episode_id` INTEGER NOT NULL (FK episodes.id ON DELETE CASCADE)
- `number` INTEGER NOT NULL
- UNIQUE(episode_id, number)

### steps
- `id` INTEGER PRIMARY KEY
- `bank_id` INTEGER NOT NULL (FK banks.id ON DELETE CASCADE)
- `title` TEXT NOT NULL
- `quests` TEXT NULL
- `items_to_keep` TEXT NULL
- `skill_target_xp` INTEGER NULL
- `area` TEXT NULL
- `status` TEXT NOT NULL DEFAULT 'not_started' (enum: not_started | in_progress | done)
- `created_at` TEXT NOT NULL (ISO UTC)
- `completed_at` TEXT NULL (ISO UTC)
- `notes` TEXT NULL

### settings
- `name` TEXT PRIMARY KEY
- `value` TEXT

### Indexes:
- steps(bank_id)
- steps(status)
- steps(completed_at)

## 8. Seed Content (Initial)

### Episode 1, Bank 1 (6-10 granular steps):
1. Lumbridge setup and Restless Ghost start (items: starter sells/buys; keep shrimps)
2. X Marks the Spot step 1 with Veos (note: don't bank lamp yet)
3. Rune Mysteries intro (Duke Horacio; logs upstairs)
4. Kitchen supplies and filled containers (jug/bowl/knife; fill)
5. Druidic Ritual prep (kill giant rat; bones + raw rat meat)
6. Ghostspeak amulet & leather gloves/boots (Father Urhney; wield)
7. Wizards' Tower tasks; Sedridor; chicken feather
8. Forestry kit; bank at Draynor

### Episode 2, Bank 28 (reference):
1. Thieve Hosidius fruit stalls to 34,512 XP (keep: 5 redberries; all Golovanova; Strange fruit; 1 jangerberries)
2. Hand-in at Arceuus (Regath) and Hosidius (Horace)
3. Bank specified fruits at west-side chest
4. Minecart to Kingstown → Arceuus orb activation

## 9. CLI Commands (Spec)

### Core Commands

**`hcim init`**
- Initializes DB; applies schema; creates settings if missing

**`hcim seed bank1`**
- Inserts Episode 1, Bank 1 steps (idempotent: don't duplicate)

**`hcim seed bank28`**
- Inserts Episode 2, Bank 28 steps (optional)

**`hcim list [--episode "Episode 1"] [--bank 1] [--status not_started|in_progress|done]`**
- Displays table: ID | Episode | Bank | Title | Status | XP target | Area

**`hcim show <step_id>`**
- Displays full details, including quests, items_to_keep, timestamps, notes

**`hcim start <step_id>`**
- Sets status=in_progress (no timestamp change)

**`hcim done <step_id>`**
- Sets status=done and completed_at=now (once only)

**`hcim note <step_id> "<text>"`**
- Appends timestamped note

**`hcim progress [--episode "Episode 1"] [--bank 1]`**
- Prints counts by status and progress percentage (done/total)

**`hcim set-bank <number>`**
- Persists current bank in settings (infers episode from existing data)

**`hcim current`**
- Shows first not_started in current bank; if none, first in_progress; else "All steps complete"

**`hcim next start`**
- Marks next pending step in current bank as in_progress

**`hcim next done`**
- Marks next pending step in current bank as done

### Validation:
- Status transitions: only allow the three enums
- ID lookups: 404-like message on missing step

## 10. UX Behavior

- Human-friendly tables via tabulate
- Clear errors on invalid filters / empty results
- Append notes with ISO timestamps
- "Done" is idempotent and preserves first completion time

## 11. Persistence & Safety

- SQLite file `hcim.db` in project or OS-appropriate data dir
- Use parameterized SQL to avoid injection
- WAL mode enabled for safe concurrent reads (optional)
- Simple migration path: schema version in settings; upgrade scripts if needed

## 12. Testing (pytest)

Tests cover:
- Schema creation
- Seeding (counts and expected fields)
- Status transitions (start→done) and timestamps
- Filters (episode/bank/status) return expected rows
- "current" and "next" logic edge cases
- Use temp db paths for isolation

## 13. Packaging & Deployment

- Package metadata (name: hcim-tracker, version: 0.1.0)
- Entry point (console_scripts): `hcim = app:app`
- Install locally:
  - `pip install -e .`
  - `hcim init` → `hcim seed bank1` → `hcim list --bank 1`
- Optional single-file build:
  - PyInstaller --onefile app.py

## 14. Project Structure

```
hcim-tracker/
├── src/
│   └── hcim_tracker/
│       ├── __init__.py
│       ├── app.py          # CLI
│       ├── db.py           # Connection, schema init
│       ├── models.py       # CRUD operations
│       └── seeds/
│           ├── bank1.json  # Optional
│           └── bank28.json # Optional
├── db/
│   └── schema.sql
├── tests/
│   └── test_tracker.py
├── docs/
│   ├── PROJECT_SPEC.md     # This file
│   ├── CURRICULUM.md
│   ├── LEARNING_LOG.md
│   ├── CONCEPTS.md
│   ├── SETUP.md
│   └── WARP.md
├── README.md
├── pyproject.toml
├── requirements.txt
├── .gitignore
└── hcim.db                 # Generated (not committed)
```

## 15. Milestones & Acceptance Criteria

**M0: Documentation Phase** ✅
- All spec and learning docs created
- Git initialized
- Project structure in place

**M1: Schema + Init Command**
- Tables exist; `hcim init` prints success
- Schema includes all tables with proper constraints

**M2: Seeding Bank 1**
- `hcim seed bank1` inserts expected rows
- `hcim list` shows them correctly

**M3: Status Transitions**
- `start`/`done`/`note` commands work
- Timestamps are correct

**M4: Filters & Progress**
- `hcim list` filters work (episode/bank/status)
- `hcim progress` prints correct counts and percentages

**M5: Current/Next**
- `hcim set-bank` persists current bank
- `hcim current`/`next` work as specified

**M6: Tests**
- pytest all green on core flows
- Coverage > 80%

**M7: Packaging**
- `hcim` runs as installed command
- README explains usage
- Ready for distribution

**Acceptance**: All milestones pass; app usable for tracking Episode 1, Bank 1 end-to-end with clean output and persistence.

## 16. Extensibility (Future)

- Data-driven seeding from JSON/YAML for all banks
- TUI (Textual/Rich) with panels and hotkeys
- Export to CSV/Markdown for sharing
- Web UI (Flask/FastAPI) for dashboard views

## 17. Example Interaction (Happy Path)

```bash
$ hcim init
✅ Database initialized successfully!

$ hcim seed bank1
✅ Seeded Episode 1, Bank 1 (8 steps)

$ hcim set-bank 1
✅ Current bank set to 1

$ hcim list --bank 1
ID  Episode    Bank  Title                              Status       XP Target  Area
──  ─────────  ────  ─────────────────────────────────  ───────────  ─────────  ──────────
 1  Episode 1     1  Lumbridge setup and Restless...    not_started            Lumbridge
 2  Episode 1     1  X Marks the Spot step 1 with...    not_started            Lumbridge
...

$ hcim current
📍 Next step: Lumbridge setup and Restless Ghost start

$ hcim start 1
✅ Started: Lumbridge setup and Restless Ghost start

$ hcim note 1 "Did diary pickpocket and shop sells"
✅ Note added to step 1

$ hcim done 1
✅ Completed: Lumbridge setup and Restless Ghost start

$ hcim progress --bank 1
📊 Bank 1 Progress: 1/8 done (12.5%)
   Not Started: 7
   In Progress: 0
   Done: 1
```

---

**Version**: 1.0
**Last Updated**: 2025-12-29
**Author**: retrogramx
