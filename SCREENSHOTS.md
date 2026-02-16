# Screenshots

## Main Application Window

### Connected State
```
┌──────────────────────────────────────┐
│ 📱 Phone Internet       Connected ✓  │
│ ●                                    │
│ [🔄 Restart] [⏹ Stop]  [▶ Start]    │
│                                      │
│ Activity Log                         │
│ ┌────────────────────────────────┐  │
│ │ [12:30:45] ✓ Phone connected   │  │
│ │ [12:30:46] → 142.250.66.3      │  │
│ │ [12:30:47] → 8.8.8.8           │  │
│ │ [12:30:48] → 216.239.32.223    │  │
│ │ [12:30:49] → 157.240.2.35      │  │
│ │                                │  │
│ │                                │  │
│ │                                │  │
│ └────────────────────────────────┘  │
└──────────────────────────────────────┘
```

### Waiting State
```
┌──────────────────────────────────────┐
│ 📱 Phone Internet       Waiting...   │
│ ●                                    │
│ [🔄 Restart] [⏹ Stop]  [▶ Start]    │
│                                      │
│ Activity Log                         │
│ ┌────────────────────────────────┐  │
│ │ [12:25:10] ▶ Service starting  │  │
│ │ [12:25:15] ✓ Phone connected   │  │
│ │                                │  │
│ │ Establishing tunnel...         │  │
│ │                                │  │
│ └────────────────────────────────┘  │
└──────────────────────────────────────┘
```

### Disconnected State
```
┌──────────────────────────────────────┐
│ 📱 Phone Internet       No phone     │
│ ●                                    │
│ [🔄 Restart] [⏹ Stop]  [▶ Start]    │
│                                      │
│ Activity Log                         │
│ ┌────────────────────────────────┐  │
│ │ === Waiting for activity ===   │  │
│ │                                │  │
│ │ Connect phone via USB          │  │
│ │ Enable USB Tethering           │  │
│ │                                │  │
│ └────────────────────────────────┘  │
└──────────────────────────────────────┘
```

## Terminal Installation

```bash
$ ./install.sh

╔═══════════════════════════════════════════╗
║   Phone Internet Manager - Installer     ║
║   Share laptop WiFi with phone via USB    ║
╚═══════════════════════════════════════════╝

==> Checking Python version...
✓ Python 3.12 found
==> Installing dependencies...
✓ Dependencies installed
==> Creating installation directory...
✓ Directory created: /opt/gnirehtet
==> Downloading gnirehtet...
✓ Downloaded gnirehtet v2.5.1
==> Extracting gnirehtet...
✓ Gnirehtet installed
==> Creating wrapper script...
✓ Wrapper script created
==> Creating systemd service...
✓ Systemd service created
==> Setting up log file...
✓ Log file created
==> Configuring passwordless controls...
✓ Passwordless controls configured
==> Installing GUI application...
✓ GUI application installed
==> Creating desktop launcher...
✓ Desktop launcher created
==> Enabling auto-start service...
✓ Service enabled and started
==> Checking for connected phone...
✓ Phone detected!
==> Configuring phone settings...
✓ Phone configured

╔═══════════════════════════════════════════╗
║          Installation Complete!           ║
╚═══════════════════════════════════════════╝

✓ Service is running in background
✓ GUI app available in application menu

📱 Next steps:
   1. Connect your phone via USB
   2. Enable USB Debugging on phone
   3. Launch 'Phone Internet Manager' from app menu
   4. Click START button and wait 10 seconds
```

## Phone Setup Steps

### Step 1: Enable Developer Options
```
Settings → About Phone → Tap "Build Number" 7 times
```

### Step 2: Enable USB Debugging
```
Settings → Developer Options → Enable "USB Debugging"
```

### Step 3: Allow USB Debugging Prompt
```
[Your Phone Screen]
┌────────────────────────────────┐
│  Allow USB debugging?          │
│                                │
│  The computer's RSA key        │
│  fingerprint is:               │
│  XX:XX:XX:XX:XX:XX            │
│                                │
│  ☐ Always allow from this      │
│     computer                   │
│                                │
│  [  Cancel  ] [    OK    ]    │
└────────────────────────────────┘

✓ Check "Always allow" and tap OK
```

## Application Menu Entry

```
[Applications Menu]
├── Internet
│   ├── Firefox
│   ├── Chrome
│   └── Phone Internet Manager  ← Here
├── Office
└── Utilities
```

## Color Scheme

- **Background**: `#0d1117` (Dark GitHub)
- **Text**: `#c9d1d9` (Light gray)
- **Neon Green**: `#00ff41` (Matrix style)
- **Status Green**: `#00ff41` (Connected)
- **Status Orange**: `#ffa502` (Waiting)
- **Status Red**: `#ff4757` (Disconnected)
- **Button Blue**: `#0a84ff` (iOS style)
- **Button Red**: `#ff453a` (iOS style)
- **Button Green**: `#30d158` (iOS style)
