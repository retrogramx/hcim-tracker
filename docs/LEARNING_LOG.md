# Learning Log

## Purpose

This is your personal learning journal. Use it to:
- 📝 Track what you learned each session
- 💡 Record "aha!" moments
- ❓ Note questions and challenges
- 🎯 Reflect on progress
- 🔗 Connect concepts

**How to use**: After each coding session, spend 5-10 minutes writing a reflection. This solidifies learning and helps you pick up where you left off.

---

## Log Format

```markdown
## Session [N] - [Date] - [Milestone]

### Duration
[e.g., 2 hours]

### What I Built
- [Bullet points of what you created/implemented]

### Concepts Learned
- **[Concept Name]**: [Your explanation in your own words]

### Aha! Moments 💡
- [Things that suddenly "clicked" for you]

### Challenges & Solutions 🔧
- **Challenge**: [What you struggled with]
- **Solution**: [How you solved it or what you learned]

### Questions ❓
- [Things you're still unsure about or want to explore more]

### Next Session Goals 🎯
- [What you plan to work on next]
```

---

## Session 1 - 2025-12-29 - M0: Documentation & Setup

### Duration
~1.5 hours

### What I Built
- Configured Git with my identity (name and email)
- Created project directory structure (docs/, src/, tests/)
- Initialized Git repository
- Created .gitignore file to exclude unwanted files
- Created comprehensive documentation:
  - WARP.md (Warp AI context)
  - PROJECT_SPEC.md (technical specification)
  - CURRICULUM.md (learning roadmap)
  - LEARNING_LOG.md (this file)
  - CONCEPTS.md, SETUP.md, README.md
  - Created Git repository using GH CLI
  - Authenticated login and verified repository was created successfully
  - Verified first commit
  - Verified README.md and files are in place as expected

### Concepts Learned

**Git Version Control**:
- Git tracks changes to my code like a "time machine"
- `git init` creates a `.git/` folder that stores all history
- `--global` config applies settings to all repositories on my machine
- Not everything should be tracked (that's what .gitignore is for)

**Project Structure (src/ layout)**:
- `src/hcim_tracker/` - Python package for imports
- `docs/` - Documentation separate from code
- `tests/` - Test code separate from production code
- This is the modern Python best practice

**.gitignore Importance**:
- Prevents committing generated files (*.pyc, __pycache__)
- Excludes user data (*.db files)
- Keeps virtual environments local (venv/)
- Filters out IDE and OS files
- Must be created BEFORE first commit

**Documentation Best Practices**:
- Specs define WHAT to build
- Curriculum defines HOW to learn
- Learning logs track progress and reflection
- Having context files helps AI assistants (like Warp)

**Project Naming Convention**:
- Project name: `hcim-tracker` (with hyphen) for GitHub/PyPI
- Package name: `hcim_tracker` (with underscore) for Python imports
- This is a Python convention due to import syntax requirements

### Aha! Moments 💡
- .gitignore is like a filter - it must exist before you commit to prevent accidentally tracking the wrong files
- The `src/` layout forces you to install your package to test it, which catches import issues early
- Documentation isn't just for others - it's for "future me" when I come back to the project
- Git's --global flag means I only need to configure my identity once for all projects

### Challenges & Solutions 🔧

**Challenge**: Understanding why we need both `hcim-tracker` and `hcim_tracker`
**Solution**: Learned that GitHub/PyPI use hyphens (URL/filename safe), but Python imports can't have hyphens (they're minus operators), so we use underscores for the package name.

**Challenge**: Wasn't sure what should go in .gitignore
**Solution**: Learned the categories: Python artifacts, virtual environments, IDEs, OS files, user data. Each section has a purpose.

### Questions ❓
- How do Git branches work? (Will learn when we create feature branches)
- What's the difference between `git add` and `git commit`? (Will learn in next task)
- How does SQLite compare to PostgreSQL or MySQL? (Will learn in M1)
- What are "fixtures" in pytest? (Will learn in M6)

### Next Session Goals 🎯
- [ ] Complete remaining documentation (CONCEPTS.md, SETUP.md, README.md)
- [ ] Make first Git commit
- [ ] Create GitHub repository and push
- [ ] Start Milestone 1: Database schema design

---

## Session 2 - [DATE] - [Milestone]

### Duration
[Fill in]

### What I Built
-

### Concepts Learned

### Aha! Moments 💡

### Challenges & Solutions 🔧

### Questions ❓

### Next Session Goals 🎯

---

## Session 3 - [DATE] - [Milestone]

[Continue pattern for each session...]

---

## Key Learnings Summary

As you progress, periodically summarize major insights:

### Week 1
-

### Week 2
-

---

## Reflections

### What I'm Most Proud Of
-

### What Surprised Me
-

### How My Understanding Has Evolved
-

### Skills I've Developed
-

---

## Future Learning Goals

### Short-term (This Project)
- [ ] Master SQL queries
- [ ] Understand Python packaging
- [ ] Write effective tests
- [ ] Use Git confidently

### Long-term (Beyond This Project)
- [ ] Learn web frameworks (Flask/FastAPI)
- [ ] Build REST APIs
- [ ] Deploy applications
- [ ] Contribute to open source

---

**Remember**: Learning to code is a journey, not a race. Celebrate every small win! 🎉
