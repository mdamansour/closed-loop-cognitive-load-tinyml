# File Types & .gitignore Coverage

## ✅ What Gets Ignored (You'll Never See These in Git)

### MATLAB/Simulink Temporary Files
```
✓ *.asv           (autosave)
✓ *.autosave
✓ *.slxc          (cache)
✓ *.mexw64        (compiled)
✓ slprj/          (Simulink project cache)
✓ codegen/        (generated code)
✓ *_ert_rtw/      (Embedded Coder outputs)
✓ *_grt_rtw/      (Generic Real-Time outputs)
```

### LaTeX Temporary Files
```
✓ *.aux           (auxiliary)
✓ *.log           (compile log)
✓ *.toc           (table of contents)
✓ *.out           (hyperref)
✓ *.fls           (file list)
✓ *.synctex.gz    (SyncTeX)
✓ *.bbl           (bibliography)
```

### Python Temporary Files
```
✓ __pycache__/    (bytecode cache)
✓ *.pyc           (compiled Python)
✓ *.pyo
✓ *.pyd
✓ venv/           (virtual environment)
✓ env/
✓ .venv/
✓ *.egg-info/     (package metadata)
```

### C/C++ Build Artifacts
```
✓ *.o             (object files)
✓ *.obj
✓ *.exe           (executables)
✓ *.out
✓ *.a             (static libraries)
✓ *.so            (shared libraries)
✓ *.dll
✓ build/          (build directory)
✓ cmake-build-*/
```

### IDE & Editor Files
```
✓ .vscode/        (VS Code workspace)
✓ .vs/            (Visual Studio)
✓ .idea/          (JetBrains)
✓ *.swp           (Vim swap)
✓ *~              (backup files)
✓ .DS_Store       (macOS)
✓ Thumbs.db       (Windows thumbnails)
```

### Large Data & Models
```
✓ data/raw/*.csv
✓ data/raw/*.mat
✓ data/processed/*.npy
✓ models/trained/*.h5
✓ models/trained/*.pkl
✓ *.tfrecord
```

### Internal & Sensitive
```
✓ .internal/      (ALL proprietary files)
✓ *.proprietary
✓ *.confidential
✓ credentials/
✓ *.key
✓ *.pem
✓ .env            (environment variables)
```

### Misc Temporary
```
✓ *.tmp
✓ *.temp
✓ *.bak
✓ *.backup
✓ *.old
✓ logs/
```

---

## ❌ What Gets Committed (Clean Source Only)

### Source Code
```
✓ *.py            (Python source)
✓ *.c, *.h        (C source/headers)
✓ *.cpp, *.hpp    (C++ source/headers)
✓ *.m             (MATLAB scripts)
✓ *.slx           (Simulink models)
✓ *.java, *.kt    (Android source)
```

### Documentation
```
✓ *.md            (Markdown)
✓ *.tex           (LaTeX source - NOT .aux/.log)
✓ *.pdf           (optional - final PDFs only)
✓ README files
```

### Configuration
```
✓ *.yaml, *.yml
✓ *.json
✓ .gitignore
✓ .editorconfig
✓ requirements.txt
✓ CMakeLists.txt
```

### Tests
```
✓ test_*.py
✓ *_test.c
✓ Test*.m
```

---

## 🧪 Verify Your .gitignore is Working

### Check Git Status
```bash
# Should NOT show:
git status | grep -E "\.(aux|log|pyc|o|tmp)"  # Empty = good!

# Should ONLY show source files
git status --short
```

### List What Will Be Committed
```bash
# See tracked files
git ls-files

# See ignored files
git status --ignored
```

### Clean Up Already-Tracked Files
If temp files were committed before .gitignore:
```bash
# Remove from Git (keeps local files)
git rm --cached SRS.aux SRS.log SRS.toc SRS.out
git commit -m "chore: remove LaTeX temp files from tracking"

# Or clean all ignored files
git rm -r --cached .
git add .
git commit -m "chore: apply .gitignore rules to existing files"
```

---

## 🎯 Quick Test

Create a temp file and verify it's ignored:

```bash
# Create test temp file
echo "test" > test.aux

# Check Git status
git status  # Should NOT show test.aux

# Clean up
rm test.aux
```

✅ **If test.aux doesn't appear in `git status`, your .gitignore is working!**

---

## 📌 Remember

1. **Temp files are auto-ignored** - Don't worry about them cluttering Git
2. **Only source code gets committed** - Not build outputs
3. **`.internal/` is private** - Your proprietary work stays local
4. **When in doubt, check**: `git status` before committing

---

**Next**: See [NAVIGATION.md](NAVIGATION.md) for project navigation
