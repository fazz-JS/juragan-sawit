# 🤝 Contributing to Juragan Sawit

Thank you for considering contributing to Juragan Sawit! This document provides guidelines for contributing.

---

## 🎯 Ways to Contribute

### 1. 🐛 Report Bugs
Found a bug? Please report it!

**Before submitting:**
- Check existing issues
- Ensure it's reproducible
- Gather relevant information

**Bug report should include:**
- Python version
- Operating system
- Command used
- Error message
- Expected vs actual behavior

### 2. 💡 Suggest Features
Have an idea? We'd love to hear it!

**Feature requests should include:**
- Clear description
- Use case / benefit
- Possible implementation (optional)

### 3. 🔧 Submit Code
Want to code? Awesome!

**Process:**
1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

---

## 🚀 Development Setup

```bash
# Fork and clone
git clone https://github.com/YOUR_USERNAME/juragan-sawit.git
cd juragan-sawit

# Create branch
git checkout -b feature/amazing-feature

# Install in development mode
pip install -e .

# Make changes
# ... edit code ...

# Test
python JuraganSawit.py -u testuser

# Commit
git add .
git commit -m "Add amazing feature"

# Push
git push origin feature/amazing-feature

# Create Pull Request on GitHub
```

---

## 📝 Code Style

### Python Style Guide
- Follow PEP 8
- Use descriptive variable names
- Add docstrings to functions
- Keep functions focused and small
- Comment complex logic

### Example:
```python
def check_platform(self, platform_name, platform_data, username):
    """
    Check if username exists on a specific platform
    
    Args:
        platform_name: Name of the platform
        platform_data: Platform configuration dict
        username: Username to search
    
    Returns:
        dict: Result with status, confidence, url
    """
    # Implementation here
    pass
```

---

## 🆕 Adding New Platforms

### 1. Update platforms.json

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

### 2. Test the Platform

```bash
python JuraganSawit.py -u knownUsername --platform NewPlatform
```

### 3. Verify
- Test with existing username (should find)
- Test with non-existing username (should not find)
- Test with suspended account (should detect)
- Check confidence score is reasonable

### 4. Update Documentation
- Add to README.md platform list
- Update total count in metadata

---

## 🧪 Testing Guidelines

### Before Submitting PR:

**1. Test Basic Functionality**
```bash
# Quick scan
python JuraganSawit.py -u github

# Deep scan
python JuraganSawit.py -u github --mode deep

# With reports
python JuraganSawit.py -u github --html test.html
```

**2. Test Edge Cases**
```bash
# Empty username
python JuraganSawit.py -u ""

# Special characters
python JuraganSawit.py -u "user@name"

# Very long username
python JuraganSawit.py -u "verylongusernamethatmightcauseissues"
```

**3. Test on Different Platforms**
- Linux
- Windows
- macOS
- Termux (if possible)

**4. Check for Errors**
- No Python errors
- No broken imports
- No hardcoded paths
- Works with Python 3.6+

---

## 📋 Pull Request Checklist

Before submitting PR, ensure:

- [ ] Code follows PEP 8 style
- [ ] Added docstrings to new functions
- [ ] Tested on at least one platform
- [ ] No syntax errors
- [ ] No new dependencies (or discussed first)
- [ ] Updated documentation if needed
- [ ] Added example usage if applicable
- [ ] Commit messages are clear
- [ ] PR description explains changes

---

## 🔍 Code Review Process

1. **Submission**: Create PR with clear description
2. **Review**: Maintainer reviews code
3. **Feedback**: Requested changes if needed
4. **Approval**: PR approved if all good
5. **Merge**: Merged into main branch

**Expected timeline**: 1-7 days

---

## 🌟 Recognition

Contributors will be:
- Added to README.md credits
- Mentioned in release notes
- Appreciated eternally! 🙏

---

## 📞 Contact

- **Issues**: https://github.com/fazz-x/juragan-sawit/issues
- **Discussions**: GitHub Discussions
- **Author**: M Faza Kamal
- **GitHub**: https://github.com/fazz-x

---

## 💖 Thank You!

Every contribution, no matter how small, is valuable. Thank you for helping make Juragan Sawit better!

**Contributors:**
- M Faza Kamal (Author)
- [Your name could be here!]

---

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Happy Contributing! 🌴**
