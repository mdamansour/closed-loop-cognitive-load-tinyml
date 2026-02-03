# Quick Navigation Guide 🧭

**Start here** for quick access to everything you need.

---

## 🎯 I Want To...

### 📖 Understand the Project
- **Read Overview**: [README.md](README.md)
- **Read Requirements**: [docs/SRS.tex](docs/SRS.tex) or [docs/SRS.pdf](docs/SRS.pdf)
- **See Architecture**: [docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md)

### 💻 Start Coding

| Task | Go To | Quick Start |
|------|-------|-------------|
| Train ML model | [src/ml/](src/ml/README.md) | `python src/ml/training/train_model.py` |
| Embedded C/C++ | [src/embedded/](src/embedded/README.md) | `cd src/embedded/build && cmake ..` |
| MATLAB/Simulink | [src/matlab/](src/matlab/README.md) | Open `src/matlab/models/*.slx` |
| Android sensor app | [src/sensor/](src/sensor/README.md) | Open in Android Studio |

### 🔧 Configure & Deploy
- **Setup environments**: [docs/ENVIRONMENT_SETUP.md](docs/ENVIRONMENT_SETUP.md) ← **How MATLAB, Python, C++, Android work together**
- **Edit config**: [config/](config/README.md)
- **Run scripts**: [scripts/](scripts/README.md)
- **Deploy to Pi**: `python scripts/deploy.py --target 192.168.1.100`

### 🧪 Test
- **Unit tests**: `pytest tests/unit/`
- **Integration tests**: `pytest tests/integration/`
- **See test docs**: [tests/](tests/)

### 📊 Work with Data
- **Add datasets**: [data/](data/README.md)
- **View models**: [models/](models/README.md)

### 🛠️ Setup & Install
- **First-time setup**: [docs/SETUP_COMPLETE.md](docs/SETUP_COMPLETE.md)
- **Git usage**: [docs/GIT_GUIDE.md](docs/GIT_GUIDE.md)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)

### 🔌 Hardware
- **Wiring diagrams**: [hardware/](hardware/README.md)
- **BOM**: `hardware/bom.csv`
- **Setup guide**: `hardware/setup_guide.md`

---

## 📁 Simplified Directory Map

```
closed-loop-cognitive-load-tinyml/
│
├── 📄 README.md              ← Start here!
├── 📄 CONTRIBUTING.md        ← How to contribute
├── 📄 LICENSE                ← MIT License
├── 📄 CHANGELOG.md           ← Version history
├── 📄 NAVIGATION.md          ← This file
│
├── 📂 src/                   ← ALL SOURCE CODE
│   ├── embedded/             → C/C++ for Raspberry Pi
│   ├── ml/                   → Python ML training
│   ├── matlab/               → Simulink models
│   └── sensor/               → Android app
│
├── 📂 docs/                  ← ALL DOCUMENTATION
│   ├── SRS.tex/.pdf          → Requirements
│   ├── SETUP_COMPLETE.md     → Setup checklist
│   ├── GIT_GUIDE.md          → Git workflow
│   └── PROJECT_STRUCTURE.md  → Detailed structure
│
├── 📂 config/                ← Configuration files
├── 📂 scripts/               ← Utility scripts
├── 📂 data/                  ← Datasets (git-ignored)
├── 📂 models/                ← Trained models
├── 📂 hardware/              ← Hardware docs
├── 📂 tests/                 ← All tests
│
├── 📂 .internal/             ← Your private work (git-ignored)
│
├── ⚙️ .gitignore             ← Ignores temp files
├── ⚙️ .editorconfig          ← Code formatting
└── ⚙️ requirements.txt       ← Python dependencies
```

---

## 🚫 What You'll NEVER See (Auto-Ignored)

Thanks to [.gitignore](.gitignore), these are automatically hidden from Git:

### Temporary Files
- ❌ `*.aux`, `*.log`, `*.toc` (LaTeX)
- ❌ `*.asv` (MATLAB autosave)
- ❌ `*.pyc`, `__pycache__/` (Python)
- ❌ `*.tmp`, `*.swp`, `*.bak`

### Build Artifacts
- ❌ `build/`, `out/`
- ❌ `*.exe`, `*.o`, `*.obj`
- ❌ `codegen/`, `*_ert_rtw/`

### Large/Personal Files
- ❌ `data/raw/*.csv`, `*.mat`
- ❌ `models/trained/*.h5`
- ❌ `venv/`, `.vscode/`
- ❌ `.internal/` (your proprietary work)

**If you see these files**, they existed before .gitignore. Run:
```bash
git rm -r --cached .
git add .
```

---

## 🎓 Learning Path

### Day 1: Setup
1. Read [README.md](README.md)
2. Follow [docs/SETUP_COMPLETE.md](docs/SETUP_COMPLETE.md)
3. Install dependencies: `pip install -r requirements.txt`

### Day 2: Explore
1. Check out [docs/SRS.pdf](docs/SRS.pdf)
2. Browse [src/](src/) directories
3. Read READMEs in each folder

### Day 3: Code
1. Pick your domain (ML, embedded, MATLAB, sensor)
2. Read that directory's README
3. Start coding!

---

## 💡 Pro Tips

### Finding Things Fast

```bash
# Find all Python files
Get-ChildItem -Recurse -Filter "*.py"

# Search for specific code
grep -r "cognitive_load" src/

# List only directories
Get-ChildItem -Directory
```

### Keeping It Clean

```bash
# See what Git tracks
git status

# Verify temp files ignored
git status | grep -E "\.(aux|log|pyc)"  # Should be empty

# Clean build artifacts
git clean -fdx  # WARNING: Deletes all ignored files
```

### Quick Commands

```bash
# Python environment
venv\Scripts\activate

# Run tests
pytest tests/unit -v

# Deploy to Pi
python scripts/deploy.py --target 192.168.1.100

# Build embedded
cd src/embedded/build && cmake .. && make
```

---

## 🆘 Need Help?

1. **Check README** in the relevant directory
2. **Read docs**: [docs/](docs/)
3. **See examples**: Look for `*_example.*` files
4. **Ask**: Open an issue or contact maintainer

---

**TIP**: Bookmark this file! Press `Ctrl+K Ctrl+S` in VS Code to save to favorites.
