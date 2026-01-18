# 📦 Installation Guide - Ninja Sawit v2.5.0

Complete installation guide for all supported platforms.

---

## 📋 Table of Contents

- [System Requirements](#-system-requirements)
- [Quick Install](#-quick-install)
- [Platform-Specific Guides](#-platform-specific-guides)
  - [Linux](#-linux)
  - [Windows](#-windows)
  - [macOS](#-macos)
  - [Termux (Android)](#-termux-android)
- [Verification](#-verification)
- [Troubleshooting](#-troubleshooting)
- [Updating](#-updating)

---

## 📌 System Requirements

### Minimum Requirements
- **Python**: 3.6 or higher
- **pip**: Latest version recommended
- **Internet**: Required for scanning
- **Storage**: ~10 MB for code + dependencies

### Recommended
- **Python**: 3.9+ for best performance
- **RAM**: 512 MB minimum
- **Bandwidth**: Stable internet connection

---

## ⚡ Quick Install

For experienced users:

```bash
git clone https://github.com/fazz-G/Ninja-sawit-SW.git
cd Ninja-sawit-SW
pip install -r requirements.txt
python NinjaSawit.py -u test_user
```

Done! 🎉

---

## 🖥️ Platform-Specific Guides

### 🐧 Linux

#### Ubuntu / Debian / Mint

```bash
# Update package list
sudo apt update

# Install Python and Git (if not already installed)
sudo apt install python3 python3-pip git -y

# Clone repository
git clone https://github.com/fazz-G/Ninja-sawit-SW.git
cd Ninja-sawit-SW

# Install dependencies
pip3 install -r requirements.txt

# Run tool
python3 NinjaSawit.py -u username

# (Optional) Make executable
chmod +x NinjaSawit.py
./NinjaSawit.py -u username
```

#### Fedora / RHEL / CentOS

```bash
# Install Python and Git
sudo dnf install python3 python3-pip git -y
# For CentOS/RHEL 7:
# sudo yum install python3 python3-pip git -y

# Clone repository
git clone https://github.com/fazz-G/Ninja-sawit-SW.git
cd Ninja-sawit-SW

# Install dependencies
pip3 install -r requirements.txt

# Run tool
python3 NinjaSawit.py -u username
```

#### Arch Linux / Manjaro

```bash
# Install Python and Git
sudo pacman -S python python-pip git

# Clone repository
git clone https://github.com/fazz-code/NinjaSawit.git
cd NinjaSawit

# Install dependencies
pip install -r requirements.txt

# Run tool
python NinjaSawit.py -u username
```

---

### 🪟 Windows

#### Method 1: Git Bash (Recommended)

1. **Install Python**
   - Download from [python.org](https://www.python.org/downloads/)
   - ✅ Check "Add Python to PATH" during installation
   - Verify: Open Command Prompt and type:
     ```cmd
     python --version
     pip --version
     ```

2. **Install Git**
   - Download [Git for Windows](https://git-scm.com/download/win)
   - Use default installation options

3. **Clone and Setup**
   ```bash
   # Open Git Bash
   git clone https://github.com/fazz-G/Ninja-sawit-SW.git
   cd Ninja-sawit-SW
   pip install -r requirements.txt
   python NinjaSawit.py -u username
   ```

#### Method 2: PowerShell

```powershell
# Clone repository
git clone https://github.com/fazz-G/Ninja-sawit-SW.git
Set-Location Ninja-sawit-SW

# Install dependencies
pip install -r requirements.txt

# Run tool
python NinjaSawit.py -u username
```

#### Method 3: Without Git (Manual Download)

1. Download ZIP from GitHub
2. Extract to desired folder
3. Open Command Prompt in that folder:
   ```cmd
   pip install -r requirements.txt
   python NinjaSawit.py -u username
   ```

#### Windows-Specific Notes

**If Python is not recognized:**
```cmd
# Use py launcher
py -3 NinjaSawit.py -u username

# Or use full path
C:\Python39\python.exe NinjaSawit.py -u username
```

**If pip is not recognized:**
```cmd
python -m pip install -r requirements.txt
```

**For better colors in Windows:**
- Use **Windows Terminal** (recommended) instead of classic CMD
- Or use PowerShell
- Or disable colors: `python NinjaSawit.py -u username --no-color`

---

### 🍎 macOS

#### Method 1: Using Homebrew (Recommended)

```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python and Git
brew install python git

# Clone repository
git clone https://github.com/fazz-G/Ninja-sawit-SW.git
cd Ninja-sawit-SW

# Install dependencies
pip3 install -r requirements.txt

# Run tool
python3 NinjaSawit.py -u username
```

#### Method 2: System Python

```bash
# macOS includes Python3 by default

# Install pip
curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
python3 get-pip.py

# Clone repository
git clone https://github.com/fazz-code/NinjaSawit.git
cd NinjaSawit

# Install dependencies
pip3 install -r requirements.txt

# Run tool
python3 NinjaSawit.py -u username
```

---

### 📱 Termux (Android)

Perfect for mobile OSINT! 🔥

#### Initial Setup

```bash
# Update packages
pkg update && pkg upgrade -y

# Install required packages
pkg install python git -y

# Clone repository
git clone https://github.com/fazz-code/NinjaSawit.git
cd NinjaSawit

# Install dependencies
pip install -r requirements.txt

# Run tool
python NinjaSawit.py -u username
```

#### Termux Tips & Tricks

**1. Storage Permission (for saving reports):**
```bash
termux-setup-storage
```

**2. Create Shortcut Alias:**
```bash
# Add to ~/.bashrc
echo 'alias ns="python ~/Ninja-sawit-SW/NinjaSawit.py"' >> ~/.bashrc
source ~/.bashrc

# Now you can use:
ns -u username
```

**3. Alternative Aliases:**
```bash
# Sherlock mode shortcut
echo 'alias nss="python ~/Ninja-sawit-SW/NinjaSawit.py --mode sherlock"' >> ~/.bashrc

# Quick scan shortcut
echo 'alias nsq="python ~/Ninja-sawit-SW/NinjaSawit.py"' >> ~/.bashrc

source ~/.bashrc
```

**4. Update Tool:**
```bash
cd ~/Ninja-sawit-SW
git pull
pip install -r requirements.txt --upgrade
```

**5. Save Reports to Shared Storage:**
```bash
# After termux-setup-storage
python NinjaSawit.py -u username --html ~/storage/downloads/report.html
```

---

## ✅ Verification

Test your installation:

```bash
# Check Python version
python --version  # or python3 --version

# Check if platforms.json exists
ls platforms.json

# Run test scan
python NinjaSawit.py -u github --mode quick

# Check help
python NinjaSawit.py --help
```

Expected output:
```
🥷 NINJA SAWIT (NS) v2.5.0
Advanced OSINT Social Media Finder
...
[✔] GitHub (100%) : https://github.com/github
```

---

## 🔧 Troubleshooting

### Common Issues

#### ❌ "platforms.json not found"

**Problem**: Missing platform database

**Solution**:
```bash
# Ensure you're in the Ninja-sawit-SW directory
cd Ninja-sawit-SW
ls platforms.json

# If missing, re-download:
wget https://raw.githubusercontent.com/fazz-G/Ninja-sawit-SW/main/platforms.json
# or
curl -O https://raw.githubusercontent.com/fazz-G/Ninja-sawit-SW/main/platforms.json
```

#### ❌ "Module 'requests' not found"

**Problem**: Missing dependencies

**Solution**:
```bash
pip install requests
# or
pip3 install requests
# or
python -m pip install requests
```

#### ❌ "Permission denied"

**Linux/macOS Solution**:
```bash
chmod +x NinjaSawit.py
```

**Windows Solution**: Run Command Prompt as Administrator

#### ❌ "SSL Certificate Error"

**Solution**:
```bash
pip install --upgrade certifi

# For Termux:
pkg install ca-certificates
```

#### ❌ Slow Performance / Timeouts

**Solution**:
```bash
# Reduce concurrent threads
python NinjaSawit.py -u username -w 5

# Use quick mode
python NinjaSawit.py -u username --mode quick
```

#### ❌ "No module named '_ssl'"

**Termux**:
```bash
pkg install openssl
```

**Linux**:
```bash
sudo apt install libssl-dev
```

#### ❌ Colors not working on Windows

**Solutions**:
1. Use **Windows Terminal** (recommended)
2. Use PowerShell instead of CMD
3. Disable colors:
   ```cmd
   python NinjaSawit.py -u username --no-color
   ```

#### ❌ Rate Limiting / Blocked Requests

**Problem**: Too many requests to platforms

**Solution**:
```bash
# Reduce workers
python NinjaSawit.py -u username -w 3

# Use sherlock mode (fewer platforms)
python NinjaSawit.py -u username --mode sherlock

# Add delays between requests (future feature)
```

---

## 🔄 Updating

### Update to Latest Version

```bash
# Navigate to directory
cd Ninja-sawit-SW

# Save any local changes
git stash

# Pull latest code
git pull origin main

# Update dependencies
pip install -r requirements.txt --upgrade

# Verify update
python NinjaSawit.py --version
```

### Manual Update (Without Git)

1. Download latest release from GitHub
2. Backup your `platforms.json` if modified
3. Extract new files
4. Run:
   ```bash
   pip install -r requirements.txt --upgrade
   ```

---

## 🚀 Post-Installation

### Create Shortcut/Alias

**Linux/macOS (Bash)**:
```bash
echo 'alias ns="python3 ~/Ninja-sawit-SW/NinjaSawit.py"' >> ~/.bashrc
source ~/.bashrc
```

**Linux/macOS (Zsh)**:
```bash
echo 'alias ns="python3 ~/Ninja-sawit-SW/NinjaSawit.py"' >> ~/.zshrc
source ~/.zshrc
```

**Windows (PowerShell)**:
```powershell
# Open PowerShell profile
notepad $PROFILE

# Add this line:
function ns { python C:\path\to\Ninja-sawit-SW\NinjaSawit.py $args }

# Save and reload
. $PROFILE
```

### Usage After Alias

```bash
# Quick scan
ns -u username

# Sherlock mode
ns -u username --mode sherlock

# With report
ns -u username --html report.html
```

---

## 📁 File Structure

After installation:

```
Ninja-sawit-SW/
├── NinjaSawit.py          # Main script ⭐
├── platforms.json         # Platform database (required) ⭐
├── requirements.txt       # Dependencies ⭐
├── README.md             # Documentation
├── INSTALL.md            # This file
├── CHANGELOG.md          # Version history
└── LICENSE               # MIT License
```

⭐ = Essential files

---

## 🎓 First Steps After Installation

```bash
# 1. Test basic scan
python NinjaSawit.py -u github

# 2. Try sherlock mode
python NinjaSawit.py -u github --mode sherlock

# 3. Generate HTML report
python NinjaSawit.py -u github --html test_report.html

# 4. Read the help
python NinjaSawit.py --help

# 5. Try fuzzy search
python NinjaSawit.py -u fazz --fuzzy
```

---

## 📞 Need Help?

Still having issues?

1. Check [GitHub Issues](https://github.com/fazz-G/Ninja-sawit-SW/issues)
2. Create a new issue with:
   - Operating System & version
   - Python version (`python --version`)
   - Full error message
   - Steps to reproduce
3. Email: fazzid61@gmail.com

---

## ⚖️ OSINT Ethics Reminder

Before using Ninja Sawit:

✅ Ensure you have permission for your use case
✅ Respect platform Terms of Service
✅ Use for legal purposes only
✅ Protect privacy and personal data

❌ Do not use for stalking, harassment, or illegal activities

---

**Happy OSINT! 🥷🌴**

*Installation guide for Ninja Sawit v2.5.0*