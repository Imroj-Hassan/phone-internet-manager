#!/bin/bash
#
# Phone Internet Manager - Automated Installation Script
# Installs all dependencies and sets up auto-start service
#

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Functions
print_step() {
    echo -e "${BLUE}==>${NC} $1"
}

print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

# Check if running on Linux
if [[ "$OSTYPE" != "linux-gnu"* ]]; then
    print_error "This script only works on Linux systems"
    exit 1
fi

# Check if sudo is available
if ! command -v sudo &> /dev/null; then
    print_error "sudo is required but not installed"
    exit 1
fi

echo ""
echo "╔═══════════════════════════════════════════╗"
echo "║   Phone Internet Manager - Installer     ║"
echo "║   Share laptop WiFi with phone via USB    ║"
echo "╚═══════════════════════════════════════════╝"
echo ""

# Check Python version
print_step "Checking Python version..."
if ! command -v python3 &> /dev/null; then
    print_error "Python 3 is not installed"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
REQUIRED_VERSION="3.7"
if awk "BEGIN {exit !($PYTHON_VERSION >= $REQUIRED_VERSION)}"; then
    print_success "Python $PYTHON_VERSION found"
else
    print_error "Python $REQUIRED_VERSION or higher required (found $PYTHON_VERSION)"
    exit 1
fi

# Install dependencies
print_step "Installing dependencies..."
sudo apt-get update -qq
sudo apt-get install -y adb python3-tk wget unzip > /dev/null 2>&1
print_success "Dependencies installed"

# Create installation directory
print_step "Creating installation directory..."
sudo mkdir -p /opt/gnirehtet
print_success "Directory created: /opt/gnirehtet"

# Download and install gnirehtet
print_step "Downloading gnirehtet..."
cd /tmp
if [ -f "gnirehtet-rust-linux64-v2.5.1.zip" ]; then
    rm gnirehtet-rust-linux64-v2.5.1.zip
fi
wget -q https://github.com/Genymobile/gnirehtet/releases/download/v2.5.1/gnirehtet-rust-linux64-v2.5.1.zip
print_success "Downloaded gnirehtet v2.5.1"

print_step "Extracting gnirehtet..."
unzip -q gnirehtet-rust-linux64-v2.5.1.zip
sudo cp gnirehtet-rust-linux64/gnirehtet /opt/gnirehtet/
sudo cp gnirehtet-rust-linux64/gnirehtet.apk /opt/gnirehtet/
sudo chmod +x /opt/gnirehtet/gnirehtet
rm -rf gnirehtet-rust-linux64 gnirehtet-rust-linux64-v2.5.1.zip
print_success "Gnirehtet installed"

# Create wrapper script
print_step "Creating wrapper script..."
sudo tee /opt/gnirehtet/wrapper.sh > /dev/null << 'WRAPPER_EOF'
#!/bin/bash
# Gnirehtet Wrapper - Auto-reconnects when phone is plugged in

export PATH="/usr/bin:/bin:/usr/local/bin"
LOG="/var/log/gnirehtet.log"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') $1" | tee -a "$LOG"
}

log "=== Wrapper started ==="

# Wait for system to settle after boot
sleep 10

# Start ADB server
adb start-server >> "$LOG" 2>&1
sleep 2

while true; do
    # Check if phone is connected
    DEVICES=$(adb devices | grep -v "List" | grep "device$" | wc -l)
    
    if [ "$DEVICES" -gt 0 ]; then
        log "Phone detected, starting gnirehtet..."
        
        # Install APK if not already installed
        adb install -r /opt/gnirehtet/gnirehtet.apk >> "$LOG" 2>&1
        
        # Run gnirehtet relay
        /opt/gnirehtet/gnirehtet relay >> "$LOG" 2>&1
        
        log "Gnirehtet stopped, will restart in 5 seconds..."
        sleep 5
    else
        # No phone detected, wait
        sleep 5
    fi
done
WRAPPER_EOF

sudo chmod +x /opt/gnirehtet/wrapper.sh
print_success "Wrapper script created"

# Create systemd service
print_step "Creating systemd service..."
sudo tee /etc/systemd/system/gnirehtet.service > /dev/null << SERVICE_EOF
[Unit]
Description=Gnirehtet - Share laptop internet with phone via USB
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=/opt/gnirehtet
ExecStart=/opt/gnirehtet/wrapper.sh
Restart=always
RestartSec=5
StandardOutput=append:/var/log/gnirehtet.log
StandardError=append:/var/log/gnirehtet.log

[Install]
WantedBy=multi-user.target
SERVICE_EOF

print_success "Systemd service created"

# Create log file with proper permissions
print_step "Setting up log file..."
sudo touch /var/log/gnirehtet.log
sudo chown $USER:$USER /var/log/gnirehtet.log
print_success "Log file created"

# Configure sudo for passwordless service control
print_step "Configuring passwordless controls..."
echo "$USER ALL=(ALL) NOPASSWD: /bin/systemctl start gnirehtet.service, /bin/systemctl stop gnirehtet.service, /bin/systemctl restart gnirehtet.service" | sudo tee /etc/sudoers.d/gnirehtet-manager > /dev/null
sudo chmod 440 /etc/sudoers.d/gnirehtet-manager
print_success "Passwordless controls configured"

# Install GUI application
print_step "Installing GUI application..."
sudo cp phone-internet-manager.py /usr/local/bin/phone-internet-manager
sudo chmod +x /usr/local/bin/phone-internet-manager
print_success "GUI application installed"

# Create desktop entry
print_step "Creating desktop launcher..."
mkdir -p ~/.local/share/applications
cat > ~/.local/share/applications/phone-internet-manager.desktop << DESKTOP_EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Phone Internet Manager
Comment=Share laptop WiFi with phone via USB
Exec=/usr/local/bin/phone-internet-manager
Icon=phone
Terminal=false
Categories=Network;Utility;
Keywords=phone;internet;usb;tethering;
DESKTOP_EOF
print_success "Desktop launcher created"

# Enable and start service
print_step "Enabling auto-start service..."
sudo systemctl daemon-reload
sudo systemctl enable gnirehtet.service
sudo systemctl start gnirehtet.service
print_success "Service enabled and started"

# Setup phone (if connected)
print_step "Checking for connected phone..."
adb start-server > /dev/null 2>&1
sleep 2

if adb devices | grep -q "device$"; then
    print_success "Phone detected!"
    
    print_step "Configuring phone settings..."
    
    # Disable captive portal detection
    adb shell "settings put global captive_portal_mode 0" 2>/dev/null || true
    
    # Whitelist gnirehtet from battery optimization
    adb shell "dumpsys deviceidle whitelist +com.genymobile.gnirehtet" 2>/dev/null || true
    
    # Whitelist YouTube from battery optimization
    adb shell "dumpsys deviceidle whitelist +com.google.android.youtube" 2>/dev/null || true
    
    print_success "Phone configured"
else
    print_warning "No phone detected. Connect phone and enable USB debugging later."
fi

echo ""
echo "╔═══════════════════════════════════════════╗"
echo "║          Installation Complete!           ║"
echo "╚═══════════════════════════════════════════╝"
echo ""
print_success "Service is running in background"
print_success "GUI app available in application menu"
echo ""
echo "📱 Next steps:"
echo "   1. Connect your phone via USB"
echo "   2. Enable USB Debugging on phone:"
echo "      Settings → About Phone → Tap 'Build Number' 7 times"
echo "      Settings → Developer Options → Enable 'USB Debugging'"
echo "   3. Launch 'Phone Internet Manager' from app menu"
echo "   4. Click START button and wait 10 seconds"
echo ""
echo "🔧 Manual commands:"
echo "   Launch GUI:  phone-internet-manager"
echo "   Check status: systemctl status gnirehtet.service"
echo "   View logs:    tail -f /var/log/gnirehtet.log"
echo ""
echo "📖 Documentation: https://github.com/YOUR_USERNAME/phone-internet-manager"
echo ""
