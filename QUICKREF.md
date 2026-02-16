# 📋 Quick Reference Card

## Installation
```bash
curl -fsSL https://raw.githubusercontent.com/YOUR_USERNAME/phone-internet-manager/main/install.sh | bash
```

## First Time Setup
1. Connect phone via USB
2. Enable USB debugging (Settings → Developer Options)
3. Launch app: `phone-internet-manager`
4. Click **START** button

## Daily Usage
- Just plug in phone → Auto-connects!
- Or use GUI: Start/Stop/Restart buttons

## Status Meanings
- 🟢 **Green dot "Connected"** → Internet working
- 🟠 **Orange dot "Waiting"** → Connecting...
- 🟠 **Orange dot "No phone"** → Plug in phone
- 🔴 **Red dot "Stopped"** → Service off

## Common Commands
```bash
# Launch GUI
phone-internet-manager

# Check service
systemctl status gnirehtet.service

# View live logs
tail -f /var/log/gnirehtet.log

# Restart service
sudo systemctl restart gnirehtet.service

# Check phone connection
adb devices
```

## Troubleshooting

### Phone not detected
```bash
adb kill-server
adb start-server
adb devices
```

### Service won't start
```bash
sudo systemctl restart gnirehtet.service
```

### Apps don't work
- Use browser versions (youtube.com, facebook.com)
- Gnirehtet limitation, can't be fixed

### Connection drops
- Disable battery optimization on phone
- Use original USB cable
- Try different USB port

## File Locations
- **GUI App**: `/usr/local/bin/phone-internet-manager`
- **Service**: `/etc/systemd/system/gnirehtet.service`
- **Binary**: `/opt/gnirehtet/gnirehtet`
- **Logs**: `/var/log/gnirehtet.log`

## Uninstall
```bash
sudo systemctl stop gnirehtet.service
sudo systemctl disable gnirehtet.service
sudo rm -rf /opt/gnirehtet
sudo rm /etc/systemd/system/gnirehtet.service
sudo rm /usr/local/bin/phone-internet-manager
rm ~/.local/share/applications/phone-internet-manager.desktop
```

## Support
- 📖 Docs: [README.md](README.md)
- 🐛 Issues: [GitHub Issues](https://github.com/YOUR_USERNAME/phone-internet-manager/issues)
- 💬 Discuss: [GitHub Discussions](https://github.com/YOUR_USERNAME/phone-internet-manager/discussions)

## Tips
- Keep phone unlocked during use
- Disable battery saver on phone
- Use USB 3.0 port for best speed
- Browser works better than apps

---
**Phone Internet Manager** - Share laptop WiFi with phone via USB
