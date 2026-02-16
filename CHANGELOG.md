# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-02-16

### Added
- 🎨 Modern dark UI with neon green terminal logs
- 📊 Real-time connection status monitoring
- 🔄 One-click Start/Stop/Restart controls
- 🚀 Auto-start on boot via systemd service
- 🔌 Auto-reconnection when phone is plugged in
- 💚 No terminal popups - smooth button operations
- 📝 Comprehensive installation script
- 📖 Full documentation with troubleshooting guide
- 🐛 Better status detection logic
- ⚡ Fast 3-second refresh cycle
- 🎯 Button disable during operations
- 📱 Phone detection via ADB
- 🌐 Internet sharing via gnirehtet
- 🔒 Passwordless sudo for service controls
- 📋 Clean, simplified log messages
- ✨ GitHub-ready repository structure

### Technical
- Python 3.7+ Tkinter GUI
- Gnirehtet v2.5.1 reverse tethering
- systemd service for background operation
- Bash wrapper for auto-reconnection
- ADB for phone communication

### Known Limitations
- Some Android apps (YouTube, Facebook) may not work due to gnirehtet packet handling
- Browser-based versions work perfectly
- Connection may drop occasionally (auto-reconnects)

---

## Future Plans

### [1.1.0] - Planned
- [ ] Light theme option
- [ ] Connection speed monitoring
- [ ] Data usage statistics
- [ ] Multiple phone support
- [ ] Notification on connection/disconnection
- [ ] System tray icon
- [ ] Export logs feature

### [1.2.0] - Planned
- [ ] Windows support (WSL2)
- [ ] macOS support
- [ ] Alternative backends (PdaNet+ integration)
- [ ] Automatic USB WiFi adapter detection
- [ ] VPN over reverse tethering
- [ ] IPv6 support

### [2.0.0] - Vision
- [ ] Complete rewrite in Rust
- [ ] Custom VPN protocol (better stability)
- [ ] Mobile app for easy setup
- [ ] Cloud sync for settings
- [ ] Premium features (optional)

---

## Contributing

Want to add a feature? Open an issue or submit a PR!
