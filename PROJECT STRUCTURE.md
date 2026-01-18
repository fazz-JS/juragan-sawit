# 📁 Project Structure - Juragan Sawit

Complete overview of the project structure and file organization.

---

## 📂 Directory Structure

```
juragan-sawit/
├── JuraganSawit.py          # Main executable script (1000+ lines)
├── platforms.json           # Platform database (76+ platforms)
├── requirements.txt         # Python dependencies
├── README.md                # Main documentation
├── INSTALL.md               # Installation guide
├── QUICK_START.md           # Quick start guide
├── CHANGELOG.md             # Version history
├── CONTRIBUTING.md          # Contribution guidelines
├── LICENSE                  # MIT License
├── .gitignore              # Git ignore rules
└── examples.py             # Usage examples
```

---

## 📄 File Descriptions

### Core Files

#### **JuraganSawit.py** (Main Script)
- **Size**: ~1000 lines
- **Purpose**: Main OSINT scanning tool
- **Key Components**:
  - `Colors` class: Terminal color codes
  - `JuraganSawit` class: Main tool logic
  - Command-line interface
  - Multi-threaded scanning
  - Report generation

**Main Functions:**
```python
- load_platforms()          # Load platform database
- calculate_confidence()    # Score results 0-100%
- check_platform()          # Scan single platform
- generate_username_variations()  # Fuzzy search
- filter_platforms()        # Apply filters
- search_username()         # Main scan function
- print_summary()           # Display results
- save_html_report()        # Generate HTML
- save_json_report()        # Generate JSON
- save_csv_report()         # Generate CSV
```

#### **platforms.json** (Database)
- **Size**: ~500 lines
- **Format**: JSON
- **Contains**: 76+ platform definitions
- **Structure**:
```json
{
  "metadata": {
    "version": "1.0.0",
    "total_platforms": 76,
    "author": "M Faza Kamal"
  },
  "platforms": {
    "PlatformName": {
      "url": "...",
      "errorMsg": "...",
      "existsMsg": "...",
      "invalid_keywords": [],
      "category": "...",
      "reliability": "...",
      "check_type": "..."
    }
  }
}
```

#### **requirements.txt** (Dependencies)
- **Size**: 1 line
- **Purpose**: Python package dependencies
- **Contents**:
```
requests>=2.28.0
```

---

### Documentation Files

#### **README.md** (Main Documentation)
- **Size**: ~600 lines
- **Sections**:
  - Introduction & features
  - Installation instructions
  - Usage examples
  - Platform list (76+)
  - Methodology explanation
  - Examples & screenshots
  - Ethics & legal disclaimer
  - Contributing guidelines
  - License & credits

#### **INSTALL.md** (Installation Guide)
- **Size**: ~400 lines
- **Covers**:
  - Linux installation
  - macOS installation
  - Windows installation
  - Termux installation
  - Troubleshooting
  - Post-installation setup
  - FAQ

#### **QUICK_START.md** (Quick Guide)
- **Size**: ~100 lines
- **Purpose**: Get started in 3 minutes
- **Contains**:
  - Super quick install
  - Basic commands
  - Common use cases
  - Pro tips
  - Quick troubleshooting

#### **CHANGELOG.md** (Version History)
- **Size**: ~200 lines
- **Purpose**: Track all changes
- **Format**: Keep a Changelog
- **Contains**:
  - Version 1.0.0 details
  - Future roadmap
  - Release notes

#### **CONTRIBUTING.md** (Contribution Guide)
- **Size**: ~250 lines
- **Covers**:
  - How to contribute
  - Development setup
  - Code style guidelines
  - Adding platforms
  - Testing guidelines
  - PR checklist

#### **PROJECT_STRUCTURE.md** (This File)
- **Purpose**: Project overview
- **Contains**: Complete file descriptions

---

### Configuration Files

#### **.gitignore** (Git Ignore)
- **Size**: ~100 lines
- **Purpose**: Exclude files from Git
- **Ignores**:
  - Python cache files
  - Virtual environments
  - IDE files
  - OS files
  - Generated reports (HTML, JSON, CSV)
  - But keeps platforms.json

#### **LICENSE** (MIT License)
- **Size**: ~20 lines
- **Type**: MIT License
- **Copyright**: 2026 M Faza Kamal
- **Permissions**: Commercial use, modification, distribution

---

### Example Files

#### **examples.py** (Usage Examples)
- **Size**: ~60 lines
- **Purpose**: Demonstrate features
- **Contains**: 12 example commands

---

## 🔢 Statistics

### Project Stats:
- **Total Files**: 11
- **Total Lines**: 3000+
- **Code Lines**: ~1000 (Python)
- **Documentation Lines**: ~2000 (Markdown)
- **Platforms**: 76+
- **Categories**: 8

### Code Breakdown:
```
JuraganSawit.py:    1000 lines (33%)
Documentation:      2000 lines (67%)
platforms.json:      500 lines
Total:             ~3500 lines
```

### Language Distribution:
```
Python:     30%
Markdown:   65%
JSON:        4%
Other:       1%
```

---

## 🎯 Key Features by File

### JuraganSawit.py Features:
- ✅ Multi-threading (ThreadPoolExecutor)
- ✅ Confidence scoring (0-100%)
- ✅ Deep validation (content analysis)
- ✅ 3 scan modes (quick, deep, accurate)
- ✅ 3 output formats (HTML, JSON, CSV)
- ✅ Fuzzy username search
- ✅ Platform filtering (category, reliability)
- ✅ Beautiful CLI with colors
- ✅ Progress indicators
- ✅ Error handling
- ✅ Cross-platform support

### platforms.json Features:
- 📱 Social Media: 14 platforms
- 💻 Developer: 11 platforms
- 🎮 Gaming: 4 platforms
- 🎥 Content: 9 platforms
- 🎨 Creative: 7 platforms
- 💼 Professional: 5 platforms
- 💬 Forum: 9 platforms
- 💎 Chat: 2 platforms
- 🧪 Experimental: 3 platforms

---

## 🛠️ Technology Stack

### Core:
- **Language**: Python 3.6+
- **Libraries**: requests
- **Concurrency**: ThreadPoolExecutor
- **Format**: JSON, HTML, CSV

### Development:
- **Version Control**: Git
- **License**: MIT
- **Documentation**: Markdown
- **Code Style**: PEP 8

---

## 📊 File Size Overview

```
File                    Size        Lines    Purpose
─────────────────────────────────────────────────────────────
JuraganSawit.py        37 KB       ~1000    Main script
platforms.json         18 KB        ~500    Platform DB
README.md              16 KB        ~600    Main docs
INSTALL.md              9 KB        ~400    Install guide
CHANGELOG.md            5 KB        ~200    Version history
CONTRIBUTING.md         5 KB        ~250    Contribution
QUICK_START.md          2 KB        ~100    Quick guide
LICENSE                 1 KB         ~20    MIT License
requirements.txt       17 B           1     Dependencies
.gitignore              1 KB        ~100    Git ignore
examples.py             2 KB         ~60    Examples
─────────────────────────────────────────────────────────────
TOTAL                  96 KB       ~3200    All files
```

---

## 🔄 Data Flow

```
User Input
    ↓
Command Line Parser (argparse)
    ↓
JuraganSawit Class
    ↓
Load platforms.json
    ↓
Filter Platforms (by mode/category/etc)
    ↓
Generate Username Variations (if fuzzy)
    ↓
Multi-threaded Scanning
    ├→ Thread 1: Check Platform A
    ├→ Thread 2: Check Platform B
    └→ Thread N: Check Platform N
    ↓
Collect Results
    ↓
Calculate Confidence Scores
    ↓
Categorize Results
    ├→ High Confidence (90-100%)
    ├→ Medium Confidence (60-89%)
    ├→ Low Confidence (30-59%)
    ├→ Suspended
    ├→ Not Found
    └→ Errors
    ↓
Display Summary (Console)
    ↓
Generate Reports (if requested)
    ├→ HTML Report
    ├→ JSON Report
    └→ CSV Report
```

---

## 🎨 Code Organization

### Class Structure:

```python
class Colors:
    """Terminal color codes"""
    - Static color constants
    - disable() method

class JuraganSawit:
    """Main OSINT tool"""
    
    # Initialization
    - __init__()
    - load_platforms()
    
    # Core Functionality
    - check_platform()
    - calculate_confidence()
    - search_username()
    
    # Platform Management
    - filter_platforms()
    - generate_username_variations()
    
    # Output
    - print_summary()
    - save_html_report()
    - save_json_report()
    - save_csv_report()
    
    # Main Entry
    - run()
```

---

## 📦 Installation Structure

After installation:
```
/path/to/juragan-sawit/
├── JuraganSawit.py      ← Run this
├── platforms.json       ← Must be present
├── requirements.txt     ← Used for pip install
├── README.md            ← Read for help
└── [other docs]         ← Optional reference
```

**Minimum required files:**
- JuraganSawit.py
- platforms.json

**For pip install:**
- requirements.txt

---

## 🚀 Usage Patterns

### Basic Usage:
```bash
python JuraganSawit.py -u username
```

### Advanced Usage:
```bash
python JuraganSawit.py -u username \
  --mode accurate \
  --fuzzy \
  --html report.html \
  --json data.json \
  -v
```

---

## 📝 Maintenance Checklist

When updating:
- [ ] Update version in JuraganSawit.py
- [ ] Update version in platforms.json metadata
- [ ] Update version in README.md
- [ ] Add entry to CHANGELOG.md
- [ ] Test on all platforms
- [ ] Update documentation if needed
- [ ] Create git tag
- [ ] Create GitHub release

---

## 🔗 Dependencies

### Runtime:
- Python 3.6+
- requests library

### Development:
- Git (for version control)
- Text editor / IDE
- Terminal / Command Prompt

### Optional:
- Virtual environment (venv)
- Code formatter (black)
- Linter (flake8)

---

## 💡 Design Decisions

### Why JSON for platforms?
- Easy to edit
- Human-readable
- Language-agnostic
- Extensible

### Why single file script?
- Easy to distribute
- No complex installation
- Portable
- Simple to understand

### Why minimal dependencies?
- Easy to install
- Less conflicts
- Faster setup
- More portable

---

## 🎯 Future Structure Plans

### v2.0.0 Planned:
```
juragan-sawit/
├── src/
│   ├── core/
│   │   ├── scanner.py
│   │   ├── validator.py
│   │   └── reporter.py
│   ├── utils/
│   │   ├── colors.py
│   │   └── helpers.py
│   └── web/
│       ├── app.py
│       └── templates/
├── tests/
│   ├── test_scanner.py
│   └── test_validator.py
├── data/
│   └── platforms.json
├── JuraganSawit.py
└── setup.py
```

---

**This structure is designed for:**
- ✅ Easy maintenance
- ✅ Simple distribution
- ✅ Clear documentation
- ✅ Community contribution
- ✅ Professional quality

---

**Author**: M Faza Kamal  
**Project**: Juragan Sawit  
**Version**: 1.0.0  
**License**: MIT
