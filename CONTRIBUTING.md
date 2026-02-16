# Contributing to Phone Internet Manager

Thank you for considering contributing! 🎉

## 🤝 How to Contribute

### Reporting Bugs 🐛

**Before submitting a bug report:**
1. Check [existing issues](https://github.com/YOUR_USERNAME/phone-internet-manager/issues)
2. Try the [troubleshooting guide](TROUBLESHOOTING.md)
3. Test with latest version

**When reporting:**
```markdown
**Phone Model**: Samsung Galaxy M14
**Android Version**: 13
**Linux Distro**: Ubuntu 24.04
**Python Version**: 3.12

**Bug Description**:
Clear description of what went wrong

**Steps to Reproduce**:
1. Step one
2. Step two
3. Bug appears

**Logs**:
```bash
# Output of: tail -50 /var/log/gnirehtet.log
```

**Expected behavior**: What should happen
**Actual behavior**: What actually happened
```

### Suggesting Features 💡

Open an issue with:
- **Use case**: Why is this needed?
- **Proposed solution**: How should it work?
- **Alternatives**: Other ways to solve it
- **Mockups**: Screenshots/diagrams if applicable

### Pull Requests 🔧

1. **Fork the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/phone-internet-manager.git
   cd phone-internet-manager
   ```

2. **Create a branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```

3. **Make your changes**
   - Follow existing code style
   - Add comments for complex logic
   - Test thoroughly

4. **Commit with clear messages**
   ```bash
   git commit -m "Add: Feature description"
   ```
   
   Commit message format:
   - `Add: New feature`
   - `Fix: Bug description`
   - `Update: Change description`
   - `Docs: Documentation change`

5. **Push and create PR**
   ```bash
   git push origin feature/amazing-feature
   ```
   
   Then open a Pull Request with:
   - Clear description of changes
   - Link to related issues
   - Screenshots if UI changes
   - Test results

## 🎨 Code Style

### Python
```python
# Use descriptive names
def check_phone_connection():
    """Check if Android phone is connected via ADB"""
    pass

# Add docstrings for functions
def calculate_speed(bytes, seconds):
    """
    Calculate connection speed
    
    Args:
        bytes: Number of bytes transferred
        seconds: Time taken in seconds
    
    Returns:
        Speed in Mbps
    """
    return (bytes * 8) / (seconds * 1_000_000)

# Use type hints where helpful
def format_message(text: str, level: str = "info") -> str:
    return f"[{level.upper()}] {text}"
```

### Bash
```bash
#!/bin/bash
# Always use strict mode
set -e

# Use descriptive variable names
phone_connected=false

# Add comments for complex logic
# Check if phone is in developer mode
if adb devices | grep -q "device$"; then
    phone_connected=true
fi
```

### Git Commit Messages
```
Good:
✓ Add: Connection speed monitoring
✓ Fix: Status detection for Samsung phones
✓ Update: Improve log parsing performance
✓ Docs: Add troubleshooting for USB issues

Bad:
✗ update
✗ fix bug
✗ changes
✗ asdf
```

## 🧪 Testing

Before submitting:

1. **Test installation**
   ```bash
   ./install.sh
   ```

2. **Test GUI**
   ```bash
   phone-internet-manager
   # Click all buttons
   # Check status updates
   # Verify logs display
   ```

3. **Test with phone**
   - Connect/disconnect
   - Check auto-reconnection
   - Test internet browsing

4. **Test edge cases**
   - No phone connected
   - Phone unauthorized
   - Service stopped
   - Multiple phones (if applicable)

## 📝 Documentation

Update docs when:
- Adding new features → Update README.md
- Fixing bugs → Update TROUBLESHOOTING.md
- Changing UI → Update SCREENSHOTS.md
- Breaking changes → Update CHANGELOG.md

## 🏗️ Project Structure

```
phone-internet-manager/
├── phone-internet-manager.py  # Main GUI application
├── install.sh                 # Installation script
├── README.md                  # Main documentation
├── TROUBLESHOOTING.md         # Help guide
├── CHANGELOG.md              # Version history
├── SCREENSHOTS.md            # UI documentation
├── CONTRIBUTING.md           # This file
└── LICENSE                   # MIT license
```

## 🎯 Priority Areas

We'd love help with:

1. **Testing on different distros**
   - Fedora, Arch, openSUSE
   - Report what works/breaks

2. **Testing with different phones**
   - Various manufacturers
   - Different Android versions

3. **UI improvements**
   - Light theme
   - Better status indicators
   - Data usage graphs

4. **Performance optimization**
   - Faster connection detection
   - Lower CPU usage
   - Better memory management

5. **Documentation**
   - Video tutorials
   - Translated docs
   - Better screenshots

## ❓ Questions?

- **General questions**: [GitHub Discussions](https://github.com/YOUR_USERNAME/phone-internet-manager/discussions)
- **Bug reports**: [GitHub Issues](https://github.com/YOUR_USERNAME/phone-internet-manager/issues)
- **Security issues**: Email directly (don't post publicly)

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🙏 Recognition

Contributors will be:
- Listed in README.md
- Mentioned in CHANGELOG.md
- Celebrated in release notes

Thank you for making this project better! 🚀
