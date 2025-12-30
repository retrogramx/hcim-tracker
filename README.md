# HCIM Tracker

> A command-line progress tracker for B0aty's HCIM Guide V3 (Old School RuneScape)

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-in%20development-yellow.svg)]()

---

## 📖 About

**HCIM Tracker** is a lightweight CLI application that helps Old School RuneScape players track their progress through [B0aty's Hardcore Ironman Guide V3](https://oldschool.runescape.wiki/w/Guide:B0aty_HCIM_Guide_V3).

Built with Python and SQLite, it provides a fast, offline way to:
- Track quest steps, skill targets, and inventory management
- Mark steps as in-progress or complete
- Add personal notes to each step
- View progress summaries and statistics
- Organize by Episodes and Banks

**This is also a learning project!** A QA automation engineer's journey into software development, building a production-ready application from scratch with best practices.

---

## 🎯 Features

### Current (M0 - Documentation Phase)
- ✅ Project structure and documentation
- ✅ Git version control setup
- ✅ Comprehensive learning materials

### Planned

**M1: Database & Initialization**
- Database schema with Episodes, Banks, and Steps
- `hcim init` command to initialize the tracker

**M2: Data Seeding**
- Pre-populated Episode 1, Bank 1 steps
- `hcim seed` command for initial data
- `hcim list` command to view steps

**M3: Progress Tracking**
- Mark steps as in-progress or done
- Add timestamped notes
- View detailed step information

**M4: Filtering & Reports**
- Filter by episode, bank, or status
- Progress summaries with percentages
- Clean, formatted table output

**M5: Workflow Helpers**
- Smart "current step" detection
- Quick start/done commands
- Settings persistence

**M6: Testing**
- Comprehensive unit tests
- >80% code coverage
- CI/CD ready

**M7: Distribution**
- Pip-installable package
- System-wide `hcim` command
- User documentation

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- Git (for cloning)

### Installation

**Currently in development.** Once M7 is complete:

```bash
# Clone the repository
git clone https://github.com/retrogramx/hcim-tracker.git
cd hcim-tracker

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux

# Install the package
pip install -e .
```

### Usage

**Coming in M1+:**

```bash
# Initialize the database
hcim init

# Seed Episode 1, Bank 1
hcim seed bank1

# List all steps
hcim list --bank 1

# View current step
hcim current

# Mark a step as in progress
hcim start 1

# Add a note
hcim note 1 "Completed pickpocket diary task"

# Mark as done
hcim done 1

# View progress
hcim progress --bank 1
```

---

## 📁 Project Structure

```
hcim-tracker/
├── docs/                   # Documentation
│   ├── PROJECT_SPEC.md     # Technical specification
│   ├── CURRICULUM.md       # Learning roadmap
│   ├── LEARNING_LOG.md     # Developer journal
│   ├── CONCEPTS.md         # Glossary
│   ├── SETUP.md            # Environment setup
│   └── WARP.md             # Warp AI context
├── src/
│   └── hcim_tracker/       # Main Python package
│       ├── __init__.py
│       ├── app.py          # CLI commands (coming in M1)
│       ├── db.py           # Database layer (coming in M1)
│       └── models.py       # Data models (coming in M2)
├── tests/                  # Test suite (coming in M6)
├── .gitignore
└── README.md               # This file
```

---

## 🛠️ Tech Stack

- **Language**: Python 3.10+
- **CLI Framework**: [Typer](https://typer.tiangolo.com/)
- **Database**: SQLite (file-based, no server needed)
- **Output**: [tabulate](https://github.com/astanin/python-tabulate)
- **Testing**: [pytest](https://pytest.org/)
- **Package Management**: pip + pyproject.toml

---

## 📚 Documentation

Comprehensive learning materials for understanding the codebase:

- **[PROJECT_SPEC.md](docs/PROJECT_SPEC.md)** - Technical specification and requirements
- **[CURRICULUM.md](docs/CURRICULUM.md)** - 7-milestone learning path
- **[LEARNING_LOG.md](docs/LEARNING_LOG.md)** - Developer progress journal
- **[CONCEPTS.md](docs/CONCEPTS.md)** - Key concepts glossary
- **[SETUP.md](docs/SETUP.md)** - Environment setup guide
- **[WARP.md](docs/WARP.md)** - Warp terminal AI context

---

## 🎓 Learning Journey

This project is designed as a comprehensive tutorial for transitioning from QA automation to software development. It covers:

- ✅ Git version control workflow
- ✅ Project structure and documentation
- 🔲 Database design and SQL
- 🔲 CLI development with Typer
- 🔲 Python packaging and distribution
- 🔲 Testing with pytest
- 🔲 Best practices and industry standards

Each milestone builds on the previous, with detailed explanations and hands-on practice.

---

## 🤝 Contributing

This is currently a learning project, but suggestions and feedback are welcome! Feel free to:

- Open an issue for bugs or feature requests
- Submit a PR with improvements
- Share your own OSRS tracking needs

---

## 📊 Development Status

**Current Milestone**: M0 - Documentation & Setup ✅

**Progress**:
- [x] M0: Documentation & Setup
- [ ] M1: Database Schema & Init Command
- [ ] M2: Seeding Initial Data
- [ ] M3: Status Transitions & Notes
- [ ] M4: Filtering & Progress Reports
- [ ] M5: Current/Next Step Logic
- [ ] M6: Comprehensive Testing
- [ ] M7: Packaging & Distribution

---

## 📝 License

MIT License - see [LICENSE](LICENSE) file for details

---

## 🙏 Acknowledgments

- **B0aty** - For the comprehensive HCIM guide
- **Old School RuneScape Wiki** - For guide hosting and documentation
- **Typer** - For making CLI development enjoyable
- **The Python Community** - For excellent documentation and tools

---

## 🎮 About Old School RuneScape

[Old School RuneScape](https://oldschool.runescape.com/) is a massively multiplayer online role-playing game (MMORPG). A **Hardcore Ironman** (HCIM) is a challenging game mode where:
- Players cannot trade with others
- One life only (death = account becomes regular Ironman)
- Must be self-sufficient (no Grand Exchange)

**B0aty's Guide** provides an optimized route through the early game, focusing on efficient progression through quests, skills, and content.

---

## 📧 Contact

**Developer**: retrogramx
**Email**: aalvarez0295@gmail.com
**GitHub**: [@retrogramx](https://github.com/retrogramx)

---

⭐ **Star this repo** if you find it helpful for your own OSRS journey or learning path!

**Good luck on your HCIM adventure!** 🎉
