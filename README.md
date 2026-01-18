# 🌴 Juragan Sawit (JS) v1.0.0 - Advanced OSINT Social Media Finder

Advanced OSINT tool for finding social media accounts across 76+ platforms with high-accuracy detection and confidence scoring.

---

## 📋 Table of Contents

- [What is Juragan Sawit?](#-what-is-juragan-sawit)
- [Features](#-features)
- [What's New](#-whats-new-in-v100)
- [Quick Install](#-quick-install)
- [Usage](#-usage)
- [Supported Platforms](#-supported-platforms-76)
- [Scan Modes](#-scan-modes)
- [Output Formats](#-output-formats)
- [Examples](#-examples)
- [Methodology](#-methodology)
- [Ethics & Legal](#️-osint-ethics--legal-disclaimer)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)

---

## 🎯 What is Juragan Sawit?

**Juragan Sawit** is a powerful OSINT (Open Source Intelligence) tool for discovering social media accounts based on usernames. It uses advanced content validation techniques, not just HTTP status codes, providing more accurate results with a sophisticated confidence scoring system.

### 🔥 Why Juragan Sawit?

- ✅ **High Accuracy** - Deep content validation beyond HTTP 200
- 📊 **Confidence Scoring** - Every result has a confidence level (0-100%)
- 🚫 **Anti False Positive** - Detects login redirects, suspended accounts, generic pages
- 🌐 **76+ Platforms** - All platforms tested & validated
- ⚡ **Multi-threading** - Fast concurrent scanning
- 🎨 **Beautiful Reports** - HTML, JSON, and CSV output

---

## ✨ Features

### Core Features
- ✅ **76+ Verified Platforms** - Instagram, GitHub, TikTok, YouTube, and more
- ⚡ **Multi-threading** - Fast scanning with concurrent execution
- 🎯 **Advanced Validation** - Content-based validation with platform signatures
- 📊 **Confidence Scoring** - High (90-100%), Medium (60-89%), Low (30-59%)
- 🔍 **Fuzzy Search** - Automatically test username variations
- 🌈 **Beautiful CLI** - Color-coded results with progress indicators

### Advanced Features
- 🧠 **Deep Validation** - Detect suspended/banned accounts
- 🎨 **HTML Dashboard** - Professional web-based reports
- 📁 **JSON Export** - Machine-readable structured data
- 📊 **CSV Export** - Easy analysis in Excel/Google Sheets
- 🔐 **Platform Reliability** - Filter by accuracy level
- 🎲 **Smart User-Agent Rotation** - Avoid detection
- ⚠️ **OSINT Disclaimer** - Built-in ethical usage reminder

---

## 🎉 What's New in v1.0.0

### Initial Release

#### Added
- ✅ Core OSINT functionality with 76+ platforms
- 🎯 Advanced confidence scoring system (0-100%)
- 🔍 Deep content validation (not just HTTP 200)
- ⚡ Multi-threaded concurrent scanning
- 🌈 Beautiful color-coded CLI output
- 📊 Three scan modes: quick, deep, accurate
- 🎨 HTML report generation with interactive dashboard
- 📁 JSON export for machine-readable data
- 📊 CSV export for spreadsheet analysis
- 🔎 Fuzzy username search with variations
- 🎛️ Platform filtering by category, reliability, and custom selection
- 🚦 Real-time progress indicators
- ⚠️ Suspended/banned account detection
- 🎲 Smart user-agent rotation
- 📝 Comprehensive documentation
- 🔒 MIT License
- 🌐 Cross-platform support (Linux, Windows, macOS, Termux)

---

## ⚡ Quick Install

### For All Platforms

```bash
# Clone repository
git clone https://github.com/fazz-x/juragan-sawit.git
cd juragan-sawit

# Install dependencies
pip install -r requirements.txt

# Run
python JuraganSawit.py -u username
```

Done! 🎉

### Platform-Specific Instructions

<details>
<summary><b>🐧 Linux (Ubuntu / Debian / Mint)</b></summary>

```bash
# Update package list
sudo apt update

# Install Python and Git
sudo apt install python3 python3-pip git -y

# Clone repository
git clone https://github.com/fazz-x/juragan-sawit.git
cd juragan-sawit

# Install dependencies
pip3 install -r requirements.txt

# Run
python3 JuraganSawit.py -u username

# (Optional) Make executable
chmod +x JuraganSawit.py
./JuraganSawit.py -u username
```
</details>

<details>
<summary><b>🪟 Windows</b></summary>

**Prerequisites:**
1. Install Python from [python.org](https://www.python.org/downloads/)
   - ✅ Check "Add Python to PATH" during installation
2. Install Git from [git-scm.com](https://git-scm.com/download/win)

**Installation:**
```cmd
REM Clone repository
git clone https://github.com/fazz-x/juragan-sawit.git
cd juragan-sawit

REM Install dependencies
pip install -r requirements.txt

REM Run
python JuraganSawit.py -u username
```

**For better colors:**
- Use **Windows Terminal** (recommended)
- Or use PowerShell
- Or disable colors: `python JuraganSawit.py -u username --no-color`
</details>

<details>
<summary><b>🍎 macOS</b></summary>

```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python and Git
brew install python git

# Clone repository
git clone https://github.com/fazz-x/juragan-sawit.git
cd juragan-sawit

# Install dependencies
pip3 install -r requirements.txt

# Run
python3 JuraganSawit.py -u username
```
</details>

<details>
<summary><b>📱 Termux (Android)</b></summary>

Perfect for mobile OSINT! 🔥

```bash
# Update packages
pkg update && pkg upgrade -y

# Install required packages
pkg install python git -y

# Clone repository
git clone https://github.com/fazz-x/juragan-sawit.git
cd juragan-sawit

# Install dependencies
pip install -r requirements.txt

# Run
python JuraganSawit.py -u username
```

**Termux Tips:**
```bash
# Storage permission (for saving reports)
termux-setup-storage

# Create shortcut alias
echo 'alias js="python ~/juragan-sawit/JuraganSawit.py"' >> ~/.bashrc
source ~/.bashrc

# Now you can use:
js -u username
```
</details>

**For detailed installation guide, see [INSTALL.md](INSTALL.md)**

---

## 📖 Usage

### Basic Commands

```bash
# Quick scan (popular platforms only)
python JuraganSawit.py -u johndoe

# Accurate mode (high-reliability platforms)
python JuraganSawit.py -u johndoe --mode accurate

# Deep scan (all 76+ platforms)
python JuraganSawit.py -u johndoe --mode deep

# Verbose output (show all results including not found)
python JuraganSawit.py -u johndoe -v
```

### Advanced Usage

```bash
# Fuzzy search with username variations
python JuraganSawit.py -u johndoe --fuzzy --fuzzy-level high

# Select specific platforms
python JuraganSawit.py -u johndoe --platform instagram,github,twitter,tiktok

# Exclude certain platforms
python JuraganSawit.py -u johndoe --exclude facebook,linkedin

# Filter by category
python JuraganSawit.py -u johndoe --category developer

# Filter by reliability level
python JuraganSawit.py -u johndoe --reliability high

# Generate HTML report
python JuraganSawit.py -u johndoe --html report.html

# Generate JSON report
python JuraganSawit.py -u johndoe --json results.json

# Generate CSV report
python JuraganSawit.py -u johndoe --csv data.csv

# Full combo - all features
python JuraganSawit.py -u johndoe --mode accurate --fuzzy --html report.html --json data.json --csv results.csv
```

### Command Line Options

```
Required Arguments:
  -u, --username USERNAME    Target username to search

Platform Filtering:
  --platform PLATFORMS       Comma-separated list of specific platforms
  --exclude PLATFORMS        Platforms to exclude from scan
  --category CATEGORY        Filter by category (social, developer, gaming, etc)
  --reliability LEVEL        Filter by reliability (high, medium, low)

Scan Modes:
  --mode {quick,deep,accurate}
                            Scan mode (default: quick)
                            quick    : Popular platforms only (~15 platforms)
                            deep     : All platforms (76+ platforms)
                            accurate : High-reliability platforms only

Search Options:
  --fuzzy                   Enable fuzzy username search
  --fuzzy-level {medium,high}
                            Fuzzy search intensity

Output Options:
  --html FILENAME           Generate HTML report
  --json FILENAME           Generate JSON report
  --csv FILENAME            Generate CSV report
  -v, --verbose             Show verbose output (including not found)

Performance:
  -w, --workers N           Number of concurrent threads (default: 10)

Other:
  --no-color                Disable colored output
  --version                 Show version
  -h, --help                Show help message
```

---

## 🌐 Supported Platforms (76+)

### 📱 Social Media (14)
Instagram, Facebook, TikTok, Twitter/X, Threads, Snapchat, Pinterest, Tumblr, Mastodon, Bluesky, VK, Weibo, LINE, KakaoTalk

### 💻 Developer (11)
GitHub, GitLab, Bitbucket, SourceForge, Launchpad, DockerHub, PyPI, npm, Packagist, CodePen, Replit

### 🎮 Gaming (4)
Steam, EpicGames, Roblox, XboxLive

### 🎥 Content Creator (9)
YouTube, Twitch, Kick, Vimeo, Dailymotion, SoundCloud, Spotify, Bandcamp, Mixcloud

### 🎨 Creative (7)
Behance, Dribbble, DeviantArt, ArtStation, Pixiv, Unsplash, 500px

### 💼 Professional (5)
LinkedIn, AngelList, Crunchbase, AboutMe, Gravatar

### 💬 Forum & Community (9)
Reddit, Quora, StackOverflow, HackerNews, Lemmy, Kaskus, Fandom, Medium, Telegram

### 💎 Chat (2)
Telegram, Discord

### 🧪 Experimental (3)
Patreon, Ko-fi, BuyMeACoffee

**View complete platform database in `platforms.json`**

---

## 🚀 Scan Modes

| Mode | Description | Speed | Platforms | Best For |
|------|-------------|-------|-----------|----------|
| **quick** | Popular platforms only | ⚡ Fast | ~15 | Quick checks |
| **deep** | All platforms | 🐌 Slow | 76+ | Comprehensive search |
| **accurate** | High-reliability only | ⚖️ Medium | ~30 | Accurate results |

### Mode Comparison

```bash
# Quick Mode - Fast scan of popular platforms
python JuraganSawit.py -u username --mode quick
# ⏱ ~10-15 seconds | 📊 15 platforms

# Deep Mode - Complete scan of all platforms
python JuraganSawit.py -u username --mode deep
# ⏱ ~30-60 seconds | 📊 76+ platforms

# Accurate Mode - Only high-reliability platforms
python JuraganSawit.py -u username --mode accurate
# ⏱ ~15-25 seconds | 📊 ~30 platforms
```

---

## 📊 Output Formats

### 1. Console Output
Real-time colored output with progress indicators

```
[✔] GitHub               (100%) : https://github.com/fazz-x
[✔] Instagram            (95%)  : https://instagram.com/fazz-x
[✔] Twitter/X            (90%)  : https://twitter.com/fazz-x
[~] Facebook             (65%)  : https://facebook.com/fazz-x
[⚠] LinkedIn             : SUSPENDED
[✖] Discord              : Not found

SCAN SUMMARY
═════════════════════════════════════════════════════════════
✔ High Confidence (90-100%)   : 8 accounts
✔ Medium Confidence (60-89%)  : 3 accounts
~ Low Confidence (30-59%)     : 1 accounts
⚠ Suspended/Banned            : 1 accounts
✖ Not Found                   : 52 platforms
! Errors                      : 0 platforms
⏱ Time Elapsed                : 12.45s
📊 Total Checks               : 65
```

### 2. HTML Report
Interactive dashboard with:
- Statistics cards
- Sortable tables
- Clickable links
- Professional design

### 3. JSON Report
Structured data with:
- Metadata (timestamp, version)
- Complete results
- Summary statistics

### 4. CSV Report
Spreadsheet-friendly format for:
- Easy analysis in Excel
- Google Sheets compatibility
- Data processing

---

## 💡 Examples

### Example 1: Basic Scan

```bash
python JuraganSawit.py -u fazz-x
```

**Use Case:** Quick check if username exists on popular platforms

**Output:**
```
🌴 JURAGAN SAWIT (JS) v1.0.0
Advanced OSINT Social Media Finder

[*] Target Username: fazz-x
[*] Scan Mode: QUICK
[*] Platforms to Check: 15

[✔] GitHub               (100%) : https://github.com/fazz-x
[✔] Instagram            (95%)  : https://instagram.com/fazz-x
...
```

### Example 2: Deep Scan with Reports

```bash
python JuraganSawit.py -u johndoe --mode deep --html report.html --json data.json
```

**Use Case:** Comprehensive OSINT investigation with multiple report formats

### Example 3: Fuzzy Search

```bash
python JuraganSawit.py -u john --fuzzy --fuzzy-level high
```

**Use Case:** Find username variations

**Tests variations like:**
- john
- john_
- _john
- john.
- real_john
- john_official
- john123
- the_john
- john.official
- ...and more

### Example 4: Category-Specific Search

```bash
# Search developer platforms only
python JuraganSawit.py -u fazz-x --category developer

# Search social media platforms only
python JuraganSawit.py -u fazz-x --category social

# Search gaming platforms only
python JuraganSawit.py -u fazz-x --category gaming
```

**Available Categories:**
- `social` - Social media platforms
- `developer` - Developer platforms
- `gaming` - Gaming platforms
- `content` - Content creator platforms
- `creative` - Creative/art platforms
- `professional` - Professional networks
- `forum` - Forums and communities
- `chat` - Chat/messaging platforms

### Example 5: High-Reliability Search

```bash
python JuraganSawit.py -u username --reliability high
```

**Use Case:** Get only the most accurate results with minimal false positives

---

## 🧠 Methodology

### Confidence Scoring System

Juragan Sawit uses a sophisticated scoring system to determine result accuracy:

#### 1️⃣ Content-Based Detection

**Traditional approach (inaccurate):**
```python
if status_code == 200:
    return "FOUND"  # ❌ Too many false positives
```

**Juragan Sawit approach (accurate):**
```python
# Check HTTP status
if status_code != 200:
    return "NOT_FOUND"

# Check error messages
if error_msg in content:
    return "NOT_FOUND"

# Check login redirects
if "login" in redirect_url:
    return "NOT_FOUND"

# Check suspended accounts
if "suspended" in content or "banned" in content:
    return "SUSPENDED"

# Calculate confidence score
confidence = calculate_confidence()  # 0-100%
return {"status": "FOUND", "confidence": confidence}
```

#### 2️⃣ Platform Signatures

Each platform has unique signatures for accurate detection:

```json
{
  "errorMsg": "User not found",        // Message when account doesn't exist
  "existsMsg": "platform.com/user",    // Indicator account is valid
  "invalid_keywords": ["login", "suspended"],  // False positive keywords
  "reliability": "high",               // Platform detection accuracy
  "check_type": "content"              // Validation method
}
```

#### 3️⃣ Confidence Levels

| Level | Range | Meaning | Action |
|-------|-------|---------|--------|
| **High** | 90-100% | Highly reliable - account definitely exists | ✅ Trust result |
| **Medium** | 60-89% | Likely valid - small chance of false positive | ⚠️ Verify if critical |
| **Low** | 30-59% | Weak signal - needs manual verification | 🔍 Check manually |
| **Not Found** | 0% | Definitively doesn't exist | ❌ Account not found |

#### 4️⃣ Reliability Categories

**High Reliability Platforms:**
- Platform: GitHub, Instagram, YouTube, Reddit, Steam
- Features: Clear error messages, consistent responses
- Accuracy: 95-100%
- Example: GitHub returns 404 for non-existent users

**Medium Reliability Platforms:**
- Platform: Facebook, LinkedIn, Quora
- Features: Some limitations (login walls, rate limiting)
- Accuracy: 80-95%
- Example: Facebook sometimes requires login

**Low Reliability Platforms:**
- Platform: Discord, Weibo, some regional platforms
- Features: Rate limiting, CAPTCHA, inconsistent detection
- Accuracy: 60-80%
- Example: Discord limits API access

### How Confidence is Calculated

```python
confidence = 0

# Base score from platform reliability
if reliability == "high":
    confidence += 40
elif reliability == "medium":
    confidence += 25
else:
    confidence += 10

# Bonus for no error messages
if error_msg not in content:
    confidence += 30

# Bonus for exists indicators
if exists_msg in content:
    confidence += 20

# Bonus for no invalid keywords
if no invalid_keywords_found:
    confidence += 10

# Final confidence: 0-100%
return min(max(confidence, 0), 100)
```

---

## ⚠️ OSINT Ethics & Legal Disclaimer

**READ CAREFULLY BEFORE USING**

This tool is designed for **educational purposes** and **legitimate OSINT research** only.

### ✅ Acceptable Use:

- 🔒 Security research and penetration testing **(with permission)**
- 🔍 Digital forensics and incident response
- 👮 OSINT investigations for law enforcement
- 🎓 Academic research
- ✔️ Verifying your own accounts
- 🔐 Background checks for legitimate purposes
- 📊 Market research and competitive analysis

### ❌ Prohibited Use:

- 🚫 Stalking or harassment of individuals
- 🚫 Doxxing or privacy violations
- 🚫 Unauthorized surveillance
- 🚫 Identity theft or fraud
- 🚫 Any illegal activities
- 🚫 Spam or mass messaging
- 🚫 Terms of Service violations

### 📜 Legal Notes:

- **You are fully responsible** for compliance with applicable laws and regulations
- This tool **does not bypass** platform Terms of Service - it only checks public profiles
- Some platforms may **rate-limit or block** automated access
- Always **respect privacy rights** and data protection laws
- **Obtain proper authorization** before conducting investigations
- Different countries have **different laws** regarding OSINT activities

### 🌍 International Considerations:

- 🇪🇺 **EU/GDPR**: Ensure compliance with data protection regulations
- 🇺🇸 **USA**: Follow federal and state laws regarding privacy
- 🇬🇧 **UK**: Comply with Data Protection Act and Computer Misuse Act
- 🌏 **Asia**: Respect local privacy and cybersecurity laws

**By using this tool, you agree to:**
1. Use it ethically and legally
2. Respect individual privacy rights
3. Follow all applicable laws and regulations
4. Not use it for harassment or illegal purposes
5. Take full responsibility for your actions

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Ways to Contribute

1. **🐛 Report Bugs**
   - Found a bug? Create an issue on GitHub
   - Include: Python version, OS, error message, steps to reproduce

2. **💡 Suggest Features**
   - Have an idea? Share it in GitHub Issues
   - Describe the feature and its benefits

3. **🔧 Submit Code**
   - Fork the repository
   - Create a feature branch
   - Make your changes
   - Submit a pull request

### Adding New Platforms

Edit `platforms.json`:

```json
"NewPlatform": {
  "url": "https://newplatform.com/{username}",
  "errorMsg": "User not found",
  "existsMsg": "newplatform.com/{username}",
  "invalid_keywords": ["login", "suspended"],
  "category": "social",
  "reliability": "high",
  "check_type": "content"
}
```

### Development Setup

```bash
# Fork and clone
git clone https://github.com/YOUR_USERNAME/juragan-sawit.git
cd juragan-sawit

# Create branch
git checkout -b feature/amazing-feature

# Make changes and test
python JuraganSawit.py -u testuser

# Commit and push
git add .
git commit -m "Add amazing feature"
git push origin feature/amazing-feature

# Create Pull Request on GitHub
```

**For detailed contribution guidelines, see [CONTRIBUTING.md](CONTRIBUTING.md)**

---

## 🗺️ Roadmap

### v1.1.0 (Planned)
- [ ] Batch username checking from file
- [ ] Rate limiting & retry logic
- [ ] Profile picture downloading
- [ ] Screenshot capture
- [ ] Proxy support
- [ ] Custom timeout configuration

### v2.0.0 (Future)
- [ ] Web interface (Flask/FastAPI)
- [ ] REST API mode
- [ ] Docker container
- [ ] Real-time monitoring mode
- [ ] Email enumeration
- [ ] Phone number OSINT
- [ ] Machine learning for pattern detection
- [ ] Database integration

---

## 📜 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2026 M Faza Kamal

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

See [LICENSE](LICENSE) file for full details.

---

## 👨‍💻 Author

**M Faza Kamal**

- 🐙 GitHub: [@fazz-x](https://github.com/fazz-x)
- 🌴 Project: [Juragan Sawit](https://github.com/fazz-x/juragan-sawit)
- 📧 Contact: Via GitHub profile

---

## 🌟 Show Your Support

If this tool helped you, please:

- ⭐ **Star** this repository
- 🐛 **Report bugs** via Issues
- 💡 **Suggest features**
- 🔀 **Fork** and contribute
- 📢 **Share** with the community

---

## 📞 Support & Community

Need help or want to discuss?

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/fazz-x/juragan-sawit/issues)
- 💡 **Feature Requests**: [GitHub Issues](https://github.com/fazz-x/juragan-sawit/issues)
- 📖 **Documentation**: [README.md](README.md) | [INSTALL.md](INSTALL.md)
- 💬 **Discussions**: GitHub Discussions
- 📧 **Contact**: Via GitHub profile

---

## 🙏 Acknowledgments

- Inspired by various OSINT tools and methodologies
- Thanks to the open-source community
- All contributors and testers
- Python community for excellent libraries

---

## 📚 Additional Resources

### Learning OSINT:
- [OSINT Framework](https://osintframework.com/)
- [Awesome OSINT](https://github.com/jivoi/awesome-osint)
- [OSINT Techniques](https://www.osinttechniques.com/)

### Related Tools:
- WhatsMyName
- Maigret  
- Social Analyzer

### Documentation:
- 📖 [README.md](README.md) - Main documentation
- 📦 [INSTALL.md](INSTALL.md) - Installation guide
- 🚀 [QUICK_START.md](QUICK_START.md) - Quick start guide
- 📝 [CHANGELOG.md](CHANGELOG.md) - Version history
- 🤝 [CONTRIBUTING.md](CONTRIBUTING.md) - Contribution guidelines

---

## ✅ Project Status

- ✅ **Stable**: Ready for production use
- ✅ **Actively Maintained**: Regular updates
- ✅ **Well Documented**: Comprehensive guides
- ✅ **Cross-Platform**: Works everywhere
- ✅ **Open Source**: MIT Licensed

---

<div align="center">

**Made with ❤️ for OSINT Community**

**🌴 Stay Ethical, Stay Professional 🔍**

*Version 1.0.0 - High Accuracy Mode Activated* 🔥

**[⬆ Back to Top](#-juragan-sawit-js-v100---advanced-osint-social-media-finder)**

</div>
