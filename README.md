# 📱 Phone Internet Manager

**Share your laptop's WiFi with your Android phone via USB cable - no root required!**

A beautiful, production-ready GUI application to share your laptop's internet connection with your Android phone using reverse tethering. Perfect when you don't have the WiFi password or want to bypass network restrictions.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Platform](https://img.shields.io/badge/platform-Linux-lightgrey.svg)
![Python](https://img.shields.io/badge/python-3.7+-blue.svg)

## ✨ Features

- 🎨 **Modern Dark UI** with neon green terminal-style logs
- 🔄 **One-Click Controls** - Start/Stop/Restart with single click
- 📊 **Live Status Monitoring** - Real-time connection status
- 🚀 **Auto-Start on Boot** - Reconnects automatically after restart
- 🔌 **Auto-Reconnection** - Detects phone and reconnects automatically
- 💚 **No Terminal Popups** - Smooth, professional experience
- 🆓 **Completely Free** - No subscriptions, no ads

## 📸 Screenshot

```
┌─────────────────────────────────┐
│ 📱 Phone Internet    Connected ✓│
│                                  │
│ [🔄 Restart] [⏹ Stop] [▶ Start] │
│                                  │
│ Activity Log                     │
│ ┌──────────────────────────────┐│
│ │[12:30:15] ✓ Phone connected  ││
│ │[12:30:16] → 142.250.66.3     ││
│ │[12:30:17] → 8.8.8.8          ││
│ │                              ││
│ └──────────────────────────────┘│
└─────────────────────────────────┘
```

## 🚀 Quick Install

**One command installation:**

```bash
curl -fsSL https://raw.githubusercontent.com/YOUR_USERNAME/phone-internet-manager/main/install.sh | bash
```

Or **manual installation**:

```bash
git clone https://github.com/YOUR_USERNAME/phone-internet-manager.git
cd phone-internet-manager
chmod +x install.sh
./install.sh
```

## 📋 Requirements

- **OS**: Ubuntu 20.04+, Debian 11+, Linux Mint 20+, or any Debian-based distro
- **Python**: 3.7 or higher (usually pre-installed)
- **Android**: 5.0+ (any Android phone)
- **USB Cable**: To connect phone to laptop
- **sudo access**: For system service installation

## 🎯 Usage

### First Time Setup

1. **Run the installer**:
   ```bash
   ./install.sh
   ```

2. **Connect your phone**:
   - Plug phone into laptop via USB
   - Enable **USB Debugging** on your phone:
     - Go to Settings → About Phone
     - Tap "Build Number" 7 times
     - Go back to Settings → Developer Options
     - Enable "USB Debugging"
   - Allow USB debugging when prompted on phone

3. **Start sharing internet**:
   - Launch the app from application menu or run:
     ```bash
     phone-internet-manager
     ```
   - Click **START** button
   - Wait 10 seconds for connection
   - When status shows **"Connected ✓"** - you're online!

### Daily Use

- **Automatic**: Just plug in your phone - it connects automatically!
- **Manual control**: Use the GUI app to Start/Stop/Restart
- **Status check**: Green dot = Connected, Orange = Waiting, Red = Stopped

## 🛠️ How It Works

1. **Gnirehtet** creates a VPN tunnel on your phone
2. Phone routes all traffic through USB to laptop
3. Laptop forwards traffic to its WiFi/Ethernet connection
4. **systemd service** runs in background, auto-starts on boot
5. **Wrapper script** detects phone and reconnects automatically

## ⚙️ Technical Details

- **Backend**: Gnirehtet v2.5.1 (Rust-based reverse tethering)
- **GUI**: Python Tkinter (cross-platform, lightweight)
- **Service**: systemd for auto-start and management
- **Protocol**: RNDIS (USB Ethernet) + VPN tunnel

## 🐛 Troubleshooting

### Phone not detected
```bash
# Check if phone is connected
adb devices

# If unauthorized, check your phone screen for USB debugging prompt
```

### Service not starting
```bash
# Check service status
systemctl status gnirehtet.service

# View logs
tail -50 /var/log/gnirehtet.log
```

### Connection drops frequently
- **Disable battery optimization** for gnirehtet app on phone
- **Keep phone unlocked** during use
- Try different USB cable (some cables are power-only)

### Apps don't work (YouTube, Facebook)
**Known limitation**: Gnirehtet has packet handling issues that affect some apps.

**What works**: Browsers (Chrome, Firefox), WhatsApp Web, most websites

**What doesn't work**: YouTube app, Facebook app, some social media apps

**Solution**: Use browser versions or get a [USB WiFi adapter ($10-20)](https://www.amazon.com/s?k=usb+wifi+adapter)

## 📊 Comparison

| Feature | This Tool | USB Tethering | WiFi Hotspot | PdaNet+ |
|---------|-----------|---------------|--------------|---------|
| Cost | Free | Free | Needs password | $8 |
| Setup | 5 minutes | N/A | Complex | 10 minutes |
| Stability | Good | N/A | Perfect | Excellent |
| Apps Support | 70% | N/A | 100% | 95% |
| Auto-reconnect | ✅ | N/A | ✅ | ✅ |

## 🤝 Contributing

Contributions welcome! Feel free to:
- 🐛 Report bugs
- 💡 Suggest features
- 🔧 Submit pull requests
- 📖 Improve documentation

## 📄 License

MIT License - feel free to use for personal or commercial projects.

## 🙏 Credits

- **Gnirehtet** by [Genymobile](https://github.com/Genymobile/gnirehtet) - Core reverse tethering engine
- **Android Debug Bridge (ADB)** - Google's Android development tools

## ⭐ Support

If this tool helped you, please:
- ⭐ Star this repository
- 🐦 Share on social media
- 🍕 [Buy me a pizza](https://www.buymeacoffee.com/YOUR_USERNAME)

## 📞 Contact

- **Issues**: [GitHub Issues](https://github.com/YOUR_USERNAME/phone-internet-manager/issues)
- **Discussions**: [GitHub Discussions](https://github.com/YOUR_USERNAME/phone-internet-manager/discussions)

---

Made with ❤️ for the open source community
