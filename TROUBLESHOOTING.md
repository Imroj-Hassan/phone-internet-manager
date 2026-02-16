# Troubleshooting Guide

## 🔍 Common Issues and Solutions

### 1. Phone Not Detected

**Symptoms**: App shows "No phone" status

**Solutions**:
```bash
# Check if phone is connected
adb devices

# If shows "unauthorized" - check your phone screen for USB debugging prompt

# If not listed at all:
# 1. Try different USB port
# 2. Try different USB cable
# 3. Enable USB debugging on phone
# 4. Restart ADB server
adb kill-server
adb start-server
```

### 2. Service Won't Start

**Symptoms**: App shows "Stopped" and Start button doesn't work

**Solutions**:
```bash
# Check service status
systemctl status gnirehtet.service

# Check logs
tail -50 /var/log/gnirehtet.log

# Restart service manually
sudo systemctl restart gnirehtet.service

# If permission denied:
# Re-run the installer to fix sudo permissions
```

### 3. Connection Keeps Dropping

**Symptoms**: Status changes from "Connected" to "Waiting" frequently

**Solutions**:
1. **Disable battery optimization** on phone:
   - Settings → Apps → gnirehtet → Battery → Unrestricted
   
2. **Keep phone unlocked** during use

3. **Use original USB cable** (some cheap cables are power-only)

4. **Disable power saving mode** on phone

5. **Try different USB port** on laptop

### 4. Android Apps Don't Work (YouTube, Facebook)

**Symptoms**: Browser works but apps show "No internet"

**Root cause**: Gnirehtet has packet handling issues that affect some apps

**What works**:
- ✅ Browsers (Chrome, Firefox, Edge)
- ✅ WhatsApp Web
- ✅ Telegram Web
- ✅ Most websites

**What doesn't work**:
- ❌ YouTube app (use browser version)
- ❌ Facebook app (use browser version)
- ❌ Instagram app (use browser version)
- ❌ Some games

**Solutions**:
1. **Use browser versions** of apps (recommended, free)
2. **Buy USB WiFi adapter** ($10-20, works perfectly)
3. **Get WiFi password** (share via Android hotspot)
4. **Try PdaNet+** ($8 app, more stable)

### 5. "Dropping invalid packet" Errors

**Symptoms**: Logs show packet drop warnings, slow connection

**Explanation**: This is a known gnirehtet limitation, not a bug in this tool

**Workarounds**:
```bash
# Reduce connection load
# Use browser instead of apps
# Close unnecessary browser tabs
# Disable auto-updates on phone
```

### 6. GUI Won't Launch

**Symptoms**: Nothing happens when clicking app icon

**Solutions**:
```bash
# Try launching from terminal to see errors
phone-internet-manager

# If "command not found":
# Re-run installer
./install.sh

# If Python/Tkinter errors:
sudo apt-get install python3-tk
```

### 7. Slow Internet Speed

**Normal speeds**: 5-15 Mbps (good for browsing, YouTube 720p)

**If slower than expected**:
1. Check laptop's internet speed first
2. Close unused apps on phone
3. Use 5GHz WiFi if available
4. Try different USB 3.0 port
5. Restart both phone and laptop

### 8. Connection Works Once, Then Fails

**Symptoms**: Works first time, then stops after disconnect/reconnect

**Solutions**:
```bash
# Restart service
sudo systemctl restart gnirehtet.service

# Clear ADB cache
adb kill-server
rm -rf ~/.android
adb start-server

# Reinstall APK on phone
adb install -r /opt/gnirehtet/gnirehtet.apk
```

### 9. Phone Charges Slowly While Connected

**Explanation**: Data + charging uses more power

**Solutions**:
1. Use USB 3.0 port (blue color, faster charging)
2. Close power-hungry apps
3. Reduce screen brightness
4. Use airplane mode + USB debugging

### 10. Can't Enable USB Debugging

**If Developer Options not visible**:
1. Settings → About Phone
2. Find "Build Number" (might be under "Software Information")
3. Tap it **7 times rapidly**
4. Enter PIN/password if prompted
5. Go back, Developer Options now visible

**If USB debugging greyed out**:
- Some carriers/companies lock this feature
- Try factory reset (backup first!)
- Contact phone manufacturer

## 🔧 Advanced Diagnostics

### Check Full System Status
```bash
# Service status
systemctl status gnirehtet.service

# Phone connection
adb devices -l

# Recent activity
tail -30 /var/log/gnirehtet.log

# Network on phone
adb shell ifconfig | grep -A 5 tun0
```

### Manual Connection Test
```bash
# Stop service
sudo systemctl stop gnirehtet.service

# Run manually to see errors
/opt/gnirehtet/gnirehtet relay

# Should see "Client #0 connected"
# Press Ctrl+C to stop

# Start service again
sudo systemctl start gnirehtet.service
```

### Reset Everything
```bash
# Stop service
sudo systemctl stop gnirehtet.service

# Kill ADB
adb kill-server

# Clear logs
sudo truncate -s 0 /var/log/gnirehtet.log

# Restart service
sudo systemctl start gnirehtet.service

# Wait 15 seconds, check status
systemctl status gnirehtet.service
```

## 📞 Still Having Issues?

1. **Check logs**: `/var/log/gnirehtet.log`
2. **Open GitHub issue**: Include logs and phone model
3. **Join discussions**: Ask community for help

## 🆘 Uninstall

If you want to remove everything:
```bash
# Stop service
sudo systemctl stop gnirehtet.service
sudo systemctl disable gnirehtet.service

# Remove files
sudo rm -rf /opt/gnirehtet
sudo rm /etc/systemd/system/gnirehtet.service
sudo rm /etc/sudoers.d/gnirehtet-manager
sudo rm /usr/local/bin/phone-internet-manager
rm ~/.local/share/applications/phone-internet-manager.desktop

# Remove ADB (optional)
sudo apt-get remove adb

# Cleanup
sudo systemctl daemon-reload
```
