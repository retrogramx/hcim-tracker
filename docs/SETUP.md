# Environment Setup Checklist

## Purpose

This document ensures your development environment is properly configured before you start coding. Follow this checklist whenever you:
- Set up a new machine
- Clone the project on a different computer
- Help someone else get started

---

## Prerequisites

### System Requirements

- [ ] **Operating System**: macOS, Linux, or Windows with WSL2
- [ ] **Disk Space**: At least 500MB free
- [ ] **Internet**: Required for installing dependencies and pushing to GitHub

---

## Core Tools

### 1. Python

**Required Version**: Python 3.10 or higher

**Check if installed**:
```bash
python3 --version
```

**Expected output**: `Python 3.14.2` (or 3.10+)

**If not installed**:
- **macOS**: Install via [Homebrew](https://brew.sh/)
  ```bash
  brew install python@3.10
  ```
- **Linux**: Use package manager
  ```bash
  sudo apt install python3.10  # Debian/Ubuntu
  ```
- **Windows**: Download from [python.org](https://www.python.org/downloads/)

✅ **Status**: Python 3.14.2 installed

---

### 2. Git

**Required Version**: Git 2.0+

**Check if installed**:
```bash
git --version
```

**Expected output**: `git version 2.x.x`

**If not installed**:
- **macOS**: Usually pre-installed; if not: `brew install git`
- **Linux**: `sudo apt install git`
- **Windows**: Download from [git-scm.com](https://git-scm.com/)

**Configure Git** (required for commits):
```bash
git config --global user.name "retrogramx"
git config --global user.email "aalvarez0295@gmail.com"
```

**Verify**:
```bash
git config --global --list
```

✅ **Status**: Git configured

---

### 3. Code Editor

**Recommended**: Visual Studio Code (VS Code)

**Download**: [code.visualstudio.com](https://code.visualstudio.com/)

**Recommended Extensions**:
- **Python** (by Microsoft) - IntelliSense, linting, debugging
- **Pylance** (by Microsoft) - Fast Python language server
- **GitLens** - Enhanced Git integration
- **Better Comments** - Improved comment highlighting
- **indent-rainbow** - Easier indentation visualization

**Install extensions**:
1. Open VS Code
2. Press `Cmd+Shift+X` (macOS) or `Ctrl+Shift+X` (Windows/Linux)
3. Search for extension name
4. Click "Install"

✅ **Status**: VS Code installed with Python extension

---

### 4. Terminal (Optional but Recommended)

**Recommended**: Warp

**Why**: AI-powered command suggestions, better UX, workflows

**Download**: [warp.dev](https://www.warp.dev/)

**Alternative**: Use built-in terminal (Terminal.app on macOS, iTerm2, or Warp)

✅ **Status**: Using Warp terminal with project indexing enabled

---

## Project Setup

### 1. Clone or Navigate to Project

**If starting fresh** (you already did this):
```bash
cd ~/Documents/workspace/github.com/retrogramx/hcim-tracker
```

**If cloning from GitHub** (for future reference):
```bash
git clone https://github.com/retrogramx/hcim-tracker.git
cd hcim-tracker
```

---

### 2. Verify Project Structure

```bash
tree -L 2
```

**Expected structure**:
```
hcim-tracker/
├── docs/
│   ├── CONCEPTS.md
│   ├── CURRICULUM.md
│   ├── LEARNING_LOG.md
│   ├── PROJECT_SPEC.md
│   ├── SETUP.md
│   └── WARP.md
├── src/
│   └── hcim_tracker/
├── tests/
├── .gitignore
└── (README.md - coming soon)
```

---

### 3. Create Virtual Environment

**Why**: Isolates project dependencies from system Python

**Create venv**:
```bash
python3 -m venv venv
```

**Expected result**: A new `venv/` directory appears (Git ignores it via .gitignore)

**Activate venv**:

**macOS/Linux**:
```bash
source venv/bin/activate
```

**Windows**:
```bash
venv\Scripts\activate
```

**Verify activation**: Your terminal prompt should show `(venv)` prefix:
```
(venv) user@machine:~/hcim-tracker$
```

**Check Python location**:
```bash
which python3
```

**Expected**: Should point to `venv/bin/python3` (not system Python)

✅ **Status**: Virtual environment created and activated

---

### 4. Install Dependencies

**Once you have requirements.txt** (will be created in M1):
```bash
pip install -r requirements.txt
```

**For development** (includes testing tools):
```bash
pip install -e ".[dev]"  # After creating pyproject.toml
```

**Verify installation**:
```bash
pip list
```

**Expected packages** (after M1):
- typer
- tabulate
- pytest
- pytest-cov

✅ **Status**: (Pending - will install in M1)

---

### 5. Verify Git Repository

**Check status**:
```bash
git status
```

**Expected**: On branch `main`, untracked files visible

**Check remote**:
```bash
git remote -v
```

**Expected**: (After GitHub setup) Shows `origin` pointing to GitHub repo

✅ **Status**: Git repository initialized

---

## GitHub Setup

### 1. Create GitHub Account

**If you don't have one**:
- Go to [github.com](https://github.com/)
- Sign up with email: `aalvarez0295@gmail.com`
- Verify email

✅ **Status**: Account created (username: retrogramx)

---

### 2. GitHub CLI (Optional but Recommended)

**Why**: Easier repo creation and management from terminal

**Install**:
```bash
brew install gh  # macOS
```

**Authenticate**:
```bash
gh auth login
```

**Follow prompts**:
- Choose "GitHub.com"
- Choose "HTTPS"
- Choose "Login with a web browser"
- Copy code and authenticate in browser

**Verify**:
```bash
gh auth status
```

✅ **Status**: (Pending - will set up when pushing to GitHub)

---

## Development Workflow Checklist

Use this checklist for each coding session:

### Starting a Session

- [ ] Navigate to project directory
- [ ] Activate virtual environment: `source venv/bin/activate`
- [ ] Check Git status: `git status`
- [ ] Pull latest changes (if collaborating): `git pull`
- [ ] Review LEARNING_LOG.md to remember where you left off

### During Development

- [ ] Run tests frequently: `pytest`
- [ ] Check code quality: `python -m py_compile src/hcim_tracker/*.py`
- [ ] Commit frequently: `git add .` → `git commit -m "type: message"`

### Ending a Session

- [ ] Run all tests: `pytest`
- [ ] Commit final changes: `git commit -m "..."`
- [ ] Push to GitHub: `git push origin main`
- [ ] Update LEARNING_LOG.md with what you learned
- [ ] Deactivate venv: `deactivate`

---

## Troubleshooting

### Issue: "python3: command not found"

**Solution**: Python not installed or not in PATH
```bash
# macOS
brew install python@3.10

# Linux
sudo apt install python3.10
```

---

### Issue: "venv: command not found"

**Solution**: venv module might not be installed
```bash
# macOS/Linux
sudo apt install python3.10-venv  # Linux
# macOS usually has it by default
```

---

### Issue: Virtual environment won't activate

**Solution**: Check you're in project root
```bash
pwd  # Should show: .../hcim-tracker
ls venv  # Should show bin/, lib/, etc.
```

---

### Issue: "git: command not found"

**Solution**: Git not installed
```bash
# macOS
xcode-select --install  # Installs Git
brew install git  # Alternative

# Linux
sudo apt install git
```

---

### Issue: Permission denied when installing packages

**Solution**: Make sure venv is activated (should see `(venv)` in prompt)
```bash
source venv/bin/activate  # Activate first
pip install ...           # Then install
```

---

### Issue: VS Code using wrong Python interpreter

**Solution**: Select venv interpreter in VS Code
1. Press `Cmd+Shift+P` (macOS) or `Ctrl+Shift+P` (Windows/Linux)
2. Type "Python: Select Interpreter"
3. Choose the one in `./venv/bin/python3`

---

## Quick Reference Commands

| Task | Command |
|------|---------|
| Check Python version | `python3 --version` |
| Check Git version | `git --version` |
| Create venv | `python3 -m venv venv` |
| Activate venv (macOS) | `source venv/bin/activate` |
| Deactivate venv | `deactivate` |
| Install package | `pip install package-name` |
| Freeze dependencies | `pip freeze > requirements.txt` |
| Check Git status | `git status` |
| Stage changes | `git add .` |
| Commit changes | `git commit -m "message"` |
| Push to GitHub | `git push origin main` |
| Run tests | `pytest` |
| Open in VS Code | `code .` |

---

## Environment Validation Script

**Run this after setup to verify everything** (save as `check_setup.py`):

```python
#!/usr/bin/env python3
import sys
import subprocess

def check(name, command):
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {name}: OK")
            return True
        else:
            print(f"❌ {name}: FAILED")
            return False
    except Exception as e:
        print(f"❌ {name}: ERROR - {e}")
        return False

print("🔍 Checking environment setup...\n")

checks = [
    ("Python 3.10+", "python3 --version"),
    ("Git", "git --version"),
    ("Virtual Environment", "test -d venv && echo 'exists'"),
    ("Git Repository", "test -d .git && echo 'exists'"),
]

results = [check(name, cmd) for name, cmd in checks]

print(f"\n{'='*40}")
if all(results):
    print("✅ All checks passed! Ready to code!")
else:
    print("❌ Some checks failed. Review setup steps.")
print(f"{'='*40}")
```

**Run**:
```bash
python3 check_setup.py
```

---

## Next Steps

Once your environment is set up:

1. ✅ Complete M0 documentation
2. 🚀 Start M1: Database Schema & Init Command
3. 📚 Keep LEARNING_LOG.md updated
4. 🔄 Commit frequently
5. 💡 Refer to CONCEPTS.md when you forget something

---

**Last Updated**: 2025-12-29
**Keep this updated as tools/requirements change!**
