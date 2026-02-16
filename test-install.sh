#!/bin/bash
# Quick test script - verifies installation worked correctly

echo "=== Testing Phone Internet Manager Installation ==="
echo ""

# Check if binary is installed
if command -v phone-internet-manager &> /dev/null; then
    echo "✓ GUI application installed"
else
    echo "✗ GUI application not found"
    exit 1
fi

# Check if service exists
if systemctl list-unit-files | grep -q gnirehtet.service; then
    echo "✓ Systemd service installed"
else
    echo "✗ Systemd service not found"
    exit 1
fi

# Check if gnirehtet exists
if [ -f "/opt/gnirehtet/gnirehtet" ]; then
    echo "✓ Gnirehtet binary found"
else
    echo "✗ Gnirehtet binary not found"
    exit 1
fi

# Check if ADB is installed
if command -v adb &> /dev/null; then
    echo "✓ ADB installed"
else
    echo "✗ ADB not installed"
    exit 1
fi

# Check service status
if systemctl is-active --quiet gnirehtet.service; then
    echo "✓ Service is running"
else
    echo "⚠ Service is not running (this is OK if no phone connected)"
fi

# Check for phone
adb start-server > /dev/null 2>&1
sleep 1
if adb devices | grep -q "device$"; then
    echo "✓ Phone detected"
else
    echo "⚠ No phone detected (plug in phone and enable USB debugging)"
fi

echo ""
echo "=== Installation Test Complete ==="
echo ""
echo "To launch the app: phone-internet-manager"
echo "Or find 'Phone Internet Manager' in application menu"
