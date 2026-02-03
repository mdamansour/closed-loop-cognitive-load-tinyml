# Git Configuration & Usage Guide

## Initial Git Setup

If Git is not yet installed or initialized, follow these steps:

### 1. Initialize Git Repository (if needed)

```bash
cd "d:\Mega\Professinoal\Amansour\GitHub\closed-loop-cognitive-load-tinyml"
git init
```

### 2. Configure Git User (first time only)

```bash
git config --global user.name "M. Amansour"
git config --global user.email "your.email@example.com"
```

### 3. Verify .gitignore is Working

Before your first commit, verify that temporary and internal files are ignored:

```bash
git status
```

**Should NOT see:**
- ❌ `.internal/` directory
- ❌ `*.aux`, `*.log`, `*.toc` files (LaTeX temp)
- ❌ `build/` directories
- ❌ `__pycache__/` directories
- ❌ `venv/` or `env/` directories
- ❌ `*.pyc`, `*.o`, `*.exe` files

**Should see:**
- ✅ `.gitignore`
- ✅ `.editorconfig`
- ✅ `requirements.txt`
- ✅ `README.md`
- ✅ `CONTRIBUTING.md`
- ✅ `LICENSE`
- ✅ `src/` directories
- ✅ `docs/SRS.tex`
- ✅ Configuration files

### 4. First Commit

```bash
# Stage all files
git add .

# Verify staged files
git status

# Commit with descriptive message
git commit -m "feat: initial project structure with comprehensive development environment

- Organized directory structure for scalability
- Comprehensive .gitignore for MATLAB, Python, C++, LaTeX
- Python requirements and EditorConfig
- Documentation (SRS, CONTRIBUTING, PROJECT_STRUCTURE)
- README files for all major directories
- MIT License with automotive disclaimers
- Separated public/internal files"
```

### 5. Add Remote Repository (if using GitHub)

```bash
# Replace <username> with your GitHub username
git remote add origin https://github.com/<username>/closed-loop-cognitive-load-tinyml.git

# Verify remote
git remote -v

# Push to GitHub
git branch -M main
git push -u origin main
```

## Daily Git Workflow

### Making Changes

```bash
# Create a feature branch
git checkout -b feature/my-feature

# Make your changes...

# Check what changed
git status
git diff

# Stage changes
git add .

# Commit
git commit -m "feat(ml): add new cognitive load model"

# Push to remote
git push origin feature/my-feature
```

### Committing Standards

Use conventional commit format: `<type>(<scope>): <description>`

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code restructuring
- `test`: Tests
- `chore`: Build, dependencies

**Examples:**
```bash
git commit -m "feat(embedded): implement TFLite inference engine"
git commit -m "fix(matlab): resolve PIL communication timeout"
git commit -m "docs(readme): update installation instructions"
git commit -m "test(ml): add unit tests for feature extraction"
git commit -m "chore: update Python dependencies"
```

## What Gets Committed vs Ignored

### ✅ COMMITTED (Public)

**Source Code:**
- `src/embedded/*.c`, `*.h`
- `src/ml/*.py`
- `src/matlab/*.m`, `*.slx`
- `src/sensor/*.java`, `*.kt`

**Documentation:**
- `docs/*.tex`, `*.md`
- `README.md` files
- `CONTRIBUTING.md`
- `LICENSE`

**Configuration:**
- `.gitignore`
- `.editorconfig`
- `requirements.txt`
- `config/*.yaml`, `*.json`

**Tests:**
- `tests/**/*.py`, `*.c`, `*.m`

### ❌ IGNORED (Not Committed)

**Build Artifacts:**
- `build/`
- `*.exe`, `*.o`, `*.obj`
- `*.pyc`, `__pycache__/`
- `codegen/`, `*_ert_rtw/`

**Temporary Files:**
- `*.aux`, `*.log`, `*.toc` (LaTeX)
- `*.asv` (MATLAB autosave)
- `*.tmp`, `*.swp`

**Environment:**
- `venv/`, `env/`
- `.vscode/` (except settings)
- `.idea/`

**Data & Models:**
- `data/raw/*.csv`, `*.mat`
- `models/trained/*.h5`, `*.pkl`
- Use Git LFS if you need to version these

**Internal/Proprietary:**
- `.internal/` (everything inside)
- `*.proprietary`
- `credentials/`
- `*.key`, `*.pem`

## Verifying Before Commit

### Pre-Commit Checklist

```bash
# 1. Run tests
pytest tests/unit -v

# 2. Check Python formatting
black src/ml --check

# 3. Run linter
flake8 src/ml

# 4. Verify no secrets
grep -r "password\|api_key\|secret" src/

# 5. Check what will be committed
git status
git diff --staged

# 6. Verify .internal/ is ignored
git status | grep internal  # Should show nothing
```

### If You Accidentally Committed Secrets

```bash
# Remove from staging (before commit)
git reset HEAD .internal/credentials/api_keys.txt

# Remove from last commit (after commit, before push)
git reset --soft HEAD~1
git reset HEAD .internal/

# If already pushed - ROTATE CREDENTIALS IMMEDIATELY
# Then use BFG Repo-Cleaner or git filter-branch
```

## Working with Large Files (Optional)

If you need to version large models/datasets:

### Install Git LFS

```bash
git lfs install
```

### Track Large Files

```bash
git lfs track "models/trained/*.h5"
git lfs track "models/trained/*.pkl"
git lfs track "data/raw/*.mat"
git add .gitattributes
git commit -m "chore: configure Git LFS for large files"
```

### Verify LFS

```bash
git lfs ls-files
```

## Branching Strategy

```
main
├── develop
│   ├── feature/cognitive-load-estimation
│   ├── feature/adaptive-hmi
│   └── feature/pil-validation
└── release/v1.0
```

### Creating Branches

```bash
# Feature branch
git checkout develop
git checkout -b feature/my-feature

# Release branch
git checkout -b release/v1.0 develop
```

### Merging

```bash
# Merge feature to develop
git checkout develop
git merge --no-ff feature/my-feature

# Merge develop to main (release)
git checkout main
git merge --no-ff develop
git tag -a v1.0 -m "Release version 1.0"
```

## Troubleshooting

### Git Not Recognized (Windows)

1. Install Git: https://git-scm.com/download/win
2. Restart PowerShell
3. Verify: `git --version`

### .gitignore Not Working

If files are already tracked:

```bash
# Remove from Git cache (keeps local files)
git rm -r --cached .
git add .
git commit -m "fix: update .gitignore rules"
```

### Large Repository

```bash
# Clean up
git gc --aggressive --prune=now

# Check size
git count-objects -vH
```

## Resources

- **Git Documentation**: https://git-scm.com/doc
- **GitHub Guides**: https://guides.github.com/
- **Conventional Commits**: https://www.conventionalcommits.org/
- **Git LFS**: https://git-lfs.github.com/

---

**Next Step**: Run `git status` to see what files are ready to commit!
