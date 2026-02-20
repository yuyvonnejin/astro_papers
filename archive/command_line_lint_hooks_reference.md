# Command Line, Lint & Hooks Reference

A comprehensive reference guide for command-line operations, linting tools, and git hooks commonly used in development and AI engineering.

## Table of Contents
- [Command Line Vocabulary](#command-line-vocabulary)
- [Linting](#linting)
- [Git Hooks](#git-hooks)

---

## Command Line Vocabulary

### Navigation Commands

| Command | Purpose | Example | Use Case |
|---------|---------|---------|----------|
| `cd` | Change directory | `cd src/` | Navigate into subdirectories |
| `pwd` | Print working directory | `pwd` | Verify current location |
| `ls` | List files/directories | `ls -la` | Show all files including hidden |

**Common Usage:**
- `cd ..` - Move up one directory
- `cd ~` - Go to home directory
- `ls -la` - Show hidden files (`.gitignore`, `.env`) with details

---

### Reading and Inspecting Files

| Command | Purpose | Example | When to Use |
|---------|---------|---------|-------------|
| `cat` | Display file contents | `cat config.py` | View entire file |
| `head` | Show file beginning | `head -n 20 log.txt` | Preview large files |
| `tail` | Show file end | `tail -f server.log` | Monitor logs in real-time |
| `grep` | Search text patterns | `grep "TODO" src/*.py` | Find specific content |
| `find` | Locate files | `find . -name "*.py"` | Search by filename |

**Practical Examples:**
```bash
# Find all TODO comments in Python files
grep "TODO" src/*.py

# Locate all configuration files
find . -name "*.config"

# View last 50 lines of a log file
tail -n 50 app.log

# Search for function definitions
grep "def " **/*.py
```

---

### File and Directory Operations

| Command | Purpose | Example | Caution Level |
|---------|---------|---------|---------------|
| `mkdir` | Create directory | `mkdir tests/` | Safe |
| `touch` | Create empty file | `touch requirements.txt` | Safe |
| `cp` | Copy files/directories | `cp config.yaml config.bak` | Medium |
| `mv` | Move or rename | `mv old.py new.py` | Medium - overwrites |
| `rm` | Delete files/directories | `rm -rf temp/` | HIGH - irreversible |

**Safe Practices:**
```bash
# Create nested directories
mkdir -p src/models/trained

# Backup before modifying
cp important.py important.py.bak

# Remove directory with confirmation
rm -ri old_folder/

# Rename file
mv old_name.txt new_name.txt
```

---

### Writing and Editing

| Operator | Purpose | Example | Behavior |
|----------|---------|---------|----------|
| `echo` | Output text | `echo "Hello"` | Print to terminal |
| `>` | Redirect (overwrite) | `echo "text" > file.txt` | Overwrites file |
| `>>` | Redirect (append) | `echo "text" >> file.txt` | Appends to file |

**Examples:**
```bash
# Create new file with content
echo "# My Project" > README.md

# Append to existing file
echo "## Installation" >> README.md

# Write multiple lines
cat <<EOF > config.txt
line 1
line 2
line 3
EOF
```

---

### Version Control Operations

| Command | Purpose | Example | When to Use |
|---------|---------|---------|-------------|
| `git status` | Show changed files | `git status` | Before committing |
| `git add` | Stage changes | `git add .` | Prepare for commit |
| `git commit` | Save changes | `git commit -m "fix bug"` | Record changes |
| `git log` | View history | `git log --oneline` | Review commits |
| `git diff` | Show changes | `git diff file.py` | Before staging |

**Common Workflows:**
```bash
# Check what changed
git status

# Stage all changes
git add .

# Commit with message
git commit -m "Add new feature"

# View recent history
git log --oneline -10

# See unstaged changes
git diff

# See staged changes
git diff --staged
```

---

### Execution and Testing

| Command | Purpose | Example | Context |
|---------|---------|---------|---------|
| `python` | Run Python script | `python train.py` | Execute code |
| `pip install` | Install Python package | `pip install numpy` | Add dependencies |
| `npm` / `yarn` | JavaScript package manager | `npm install` | JS projects |
| `pytest` | Run Python tests | `pytest tests/` | Testing |

**Testing Commands:**
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_model.py

# Run with coverage
pytest --cov=src tests/

# Run tests matching pattern
pytest -k "test_train"

# Install from requirements
pip install -r requirements.txt
```

---

### Inspection and Debugging

| Command | Purpose | Example | Use Case |
|---------|---------|---------|----------|
| `tree` | Show directory structure | `tree -L 2` | Visualize project |
| `wc` | Count lines/words | `wc -l *.py` | Code metrics |
| `chmod` | Change permissions | `chmod +x script.sh` | Make executable |
| `du` | Disk usage | `du -sh models/` | Check folder size |

**Useful Combinations:**
```bash
# Count lines of Python code
find . -name "*.py" | xargs wc -l

# Show directory structure (2 levels)
tree -L 2

# Check size of model directory
du -sh models/

# Make script executable
chmod +x run_training.sh
```

---

## Linting

### What is Linting?

**Linting** is static code analysis that examines code without running it, identifying:
- Potential bugs
- Style violations
- Code quality issues
- Security vulnerabilities

### Common Linters

#### Python Linters

| Tool | Purpose | Example Usage |
|------|---------|---------------|
| `pylint` | Comprehensive code analysis | `pylint src/` |
| `flake8` | Style guide enforcement | `flake8 --max-line-length=100` |
| `black` | Code formatter | `black src/` |
| `mypy` | Type checking | `mypy --strict src/` |
| `bandit` | Security linter | `bandit -r src/` |

**Example Configuration (.flake8):**
```ini
[flake8]
max-line-length = 100
exclude = .git,__pycache__,venv
ignore = E203,W503
```

#### JavaScript Linters

| Tool | Purpose | Example Usage |
|------|---------|---------------|
| `eslint` | JavaScript/TypeScript linting | `eslint src/` |
| `prettier` | Code formatter | `prettier --write .` |

---

### Why Linting Matters for AI Projects

**In AI/ML Development:**

1. **Data Pipeline Consistency**
   - Catches inconsistent variable naming in complex pipelines
   - Identifies unused imports that bloat code

2. **Type Safety**
   - Verifies tensor shapes and types
   - Catches dimension mismatches before runtime

3. **Security**
   - Identifies potential data leaks
   - Flags hardcoded credentials or paths

4. **Reproducibility**
   - Enforces consistent coding standards across team
   - Reduces merge conflicts

**Example Issues Caught:**
```python
# Linter catches:
model.train()  # Undefined variable 'model'
data = load_data(pth)  # Typo in parameter name
api_key = "sk-1234"  # Hardcoded secret
```

---

## Git Hooks

### What are Git Hooks?

**Git hooks** are automated scripts that run at specific points in your Git workflow, enforcing quality standards and preventing common mistakes.

### Common Hook Types

| Hook | Trigger | Use Case |
|------|---------|----------|
| `pre-commit` | Before commit is created | Format code, run linters, check secrets |
| `pre-push` | Before push to remote | Run tests, verify builds |
| `post-merge` | After merging branches | Update dependencies, rebuild |
| `commit-msg` | When writing commit message | Enforce message format |

---

### Pre-Commit Hooks

**Most common for AI/ML projects**

**What they prevent:**
- Committing large model files (>100MB)
- Accidentally committing API keys or credentials
- Committing unformatted code
- Committing code with linting errors
- Committing to wrong branch

**Example `.pre-commit-config.yaml`:**
```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    hooks:
      - id: check-yaml
      - id: check-added-large-files
        args: ['--maxkb=100000']
      - id: detect-private-key

  - repo: https://github.com/psf/black
    hooks:
      - id: black

  - repo: https://github.com/PyCQA/flake8
    hooks:
      - id: flake8
```

**Install pre-commit:**
```bash
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

---

### Pre-Push Hooks

**Ensuring code quality before sharing**

**What they enforce:**
- All tests pass
- Code builds successfully
- No linting errors remain
- Branch is up to date

**Example `.git/hooks/pre-push`:**
```bash
#!/bin/sh

echo "Running tests before push..."
pytest tests/

if [ $? -ne 0 ]; then
    echo "Tests failed. Push aborted."
    exit 1
fi

echo "Tests passed. Proceeding with push."
```

---

### Post-Merge Hooks

**Automation after merging**

**Common uses:**
- Update Python dependencies
- Rebuild Docker containers
- Regenerate configuration files
- Update database schemas

**Example:**
```bash
#!/bin/sh

echo "Updating dependencies after merge..."
pip install -r requirements.txt

echo "Rebuilding models..."
python rebuild_configs.py
```

---

### Why Hooks Matter for AI Projects

**Data Governance:**
- Prevent committing training data or models to git
- Ensure data versioning is properly tracked (DVC, MLflow)
- Validate data file paths are relative, not absolute

**Reproducibility:**
- Enforce version pinning in requirements.txt
- Ensure experiment configs are validated
- Verify random seeds are set

**Security:**
- Block API keys, database credentials
- Prevent committing PII or sensitive datasets
- Scan for hardcoded paths to local data

**Example Scenario:**
```bash
# Pre-commit hook catches:
❌ Large model file (500MB) - use DVC instead
❌ API key in config.py
❌ Absolute path: /Users/you/data/train.csv
✅ All checks passed, commit allowed
```

---

## Complete Development Workflow

**Typical workflow combining commands, linting, and hooks:**

```bash
# 1. Check status
git status

# 2. Run linter
flake8 src/
mypy src/

# 3. Format code
black src/

# 4. Run tests
pytest tests/

# 5. Stage changes
git add .

# 6. Pre-commit hook runs automatically:
#    - Checks file sizes
#    - Runs linters
#    - Formats code
#    - Validates secrets

# 7. Commit (if pre-commit passes)
git commit -m "Add model training pipeline"

# 8. Pre-push hook runs:
#    - Runs full test suite
#    - Verifies build

# 9. Push (if pre-push passes)
git push origin feature-branch
```

---

## Best Practices

**For AI/ML Development:**

1. **Always use virtual environments**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

2. **Pin dependencies**
   ```bash
   pip freeze > requirements.txt
   ```

3. **Use .gitignore for AI projects**
   ```
   # Model files
   *.h5
   *.pkl
   models/trained/*

   # Data
   data/raw/*
   data/processed/*

   # Logs
   logs/
   *.log

   # Environment
   venv/
   .env
   ```

4. **Set up pre-commit hooks early**
   ```bash
   pip install pre-commit
   pre-commit install
   ```

5. **Use linting in CI/CD**
   ```yaml
   # .github/workflows/lint.yml
   - name: Lint with flake8
     run: flake8 src/
   ```

---

## Quick Reference Card

**Most Used Commands:**
```bash
# Navigation
cd <dir>        # Change directory
ls -la          # List all files
pwd             # Current directory

# File Operations
cat <file>      # View file
grep <pattern>  # Search text
find -name      # Find files

# Git
git status      # Check changes
git add .       # Stage all
git commit -m   # Commit
git push        # Push to remote

# Python
python <file>   # Run script
pip install     # Add package
pytest          # Run tests

# Linting
flake8 src/     # Check style
black src/      # Format code
mypy src/       # Type check
```

**Remember:** Commands, linting, and hooks work together to create a robust development pipeline that catches errors early and maintains code quality.
