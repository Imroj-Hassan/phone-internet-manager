#!/usr/bin/env python3
"""
Phone Internet Manager - Production Ready
"""

import tkinter as tk
from tkinter import scrolledtext
import subprocess
import threading
import time
from datetime import datetime

class PhoneInternetManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Phone Internet")
        self.root.geometry("450x400")
        self.root.resizable(False, False)
        
        # Dark theme with neon accents
        self.bg = "#0d1117"
        self.card = "#161b22"
        self.text = "#c9d1d9"
        self.green = "#00ff41"  # Neon green
        self.red = "#ff4757"
        self.orange = "#ffa502"
        self.gray = "#6e7681"
        self.neon_green = "#00ff41"
        
        self.root.configure(bg=self.bg)
        
        # Variables
        self.checking = False
        
        main = tk.Frame(root, bg=self.bg, padx=15, pady=15)
        main.pack(fill=tk.BOTH, expand=True)
        
        # Header with live status
        header = tk.Frame(main, bg=self.bg)
        header.pack(fill=tk.X, pady=(0, 12))
        
        tk.Label(
            header,
            text="📱 Phone Internet",
            font=("Arial", 16, "bold"),
            bg=self.bg,
            fg=self.text
        ).pack(side=tk.LEFT)
        
        self.status_indicator = tk.Label(
            header,
            text="●",
            font=("Arial", 18),
            bg=self.bg,
            fg=self.gray
        )
        self.status_indicator.pack(side=tk.RIGHT, padx=(8, 0))
        
        self.status_text = tk.Label(
            header,
            text="Starting...",
            font=("Arial", 10),
            bg=self.bg,
            fg=self.gray
        )
        self.status_text.pack(side=tk.RIGHT)
        
        # Control buttons
        btn_frame = tk.Frame(main, bg=self.bg)
        btn_frame.pack(fill=tk.X, pady=(0, 12))
        
        self.restart_btn = tk.Button(
            btn_frame,
            text="🔄 Restart",
            font=("Arial", 10, "bold"),
            bg="#0a84ff",
            fg="white",
            activebackground="#0051d5",
            activeforeground="white",
            relief=tk.FLAT,
            bd=0,
            padx=12,
            pady=8,
            cursor="hand2",
            command=self.restart_service
        )
        self.restart_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))
        
        self.stop_btn = tk.Button(
            btn_frame,
            text="⏹ Stop",
            font=("Arial", 10, "bold"),
            bg="#ff453a",
            fg="white",
            activebackground="#d72d24",
            activeforeground="white",
            relief=tk.FLAT,
            bd=0,
            padx=12,
            pady=8,
            cursor="hand2",
            command=self.stop_service
        )
        self.stop_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=4)
        
        self.start_btn = tk.Button(
            btn_frame,
            text="▶ Start",
            font=("Arial", 10, "bold"),
            bg="#30d158",
            fg="white",
            activebackground="#1fa03f",
            activeforeground="white",
            relief=tk.FLAT,
            bd=0,
            padx=12,
            pady=8,
            cursor="hand2",
            command=self.start_service
        )
        self.start_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(4, 0))
        
        # Log section
        tk.Label(
            main,
            text="Activity Log",
            font=("Arial", 10, "bold"),
            bg=self.bg,
            fg=self.text
        ).pack(anchor=tk.W, pady=(0, 6))
        
        self.log_text = scrolledtext.ScrolledText(
            main,
            font=("Courier", 9),
            bg="#010409",
            fg=self.neon_green,
            relief=tk.FLAT,
            padx=10,
            pady=10,
            wrap=tk.WORD,
            height=16,
            insertbackground=self.neon_green,
            selectbackground="#1f6feb",
            selectforeground="white"
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Initial update
        self.update_status()
    
    def run_command(self, command):
        """Run shell command silently"""
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=8
            )
            return result.stdout.strip(), result.returncode
        except Exception as e:
            return "", 1
    
    def check_status(self):
        """Check all status - improved detection"""
        # Check service
        output, _ = self.run_command("systemctl is-active gnirehtet.service 2>/dev/null")
        service_active = (output == "active")
        
        # Check phone
        output, _ = self.run_command("adb devices 2>/dev/null")
        phone_connected = False
        device_id = None
        for line in output.split('\n'):
            if '\tdevice' in line and 'List' not in line:
                phone_connected = True
                device_id = line.split('\t')[0]
                break
        
        # Check connection - improved detection
        output, _ = self.run_command("tail -20 /var/log/gnirehtet.log 2>/dev/null")
        connection_active = False
        
        if output:
            lines = output.split('\n')
            # Look for recent successful connections
            recent_open = False
            recent_disconnect = False
            
            for line in reversed(lines[-10:]):  # Check last 10 lines
                if 'Open' in line and ('TcpConnection' in line or 'UdpConnection' in line):
                    recent_open = True
                    break
                if 'Client' in line and 'disconnected' in line:
                    recent_disconnect = True
                    break
            
            # Connection is active if we see Open commands and no recent disconnect
            if recent_open and not recent_disconnect:
                connection_active = True
        
        return service_active, phone_connected, connection_active, device_id
    
    def update_status(self):
        """Update status display with better logic"""
        if self.checking:
            return
        
        self.checking = True
        service_ok, phone_ok, conn_ok, device_id = self.check_status()
        
        # Determine overall status with clear logic
        if conn_ok and phone_ok and service_ok:
            self.status_indicator.config(fg=self.green)
            self.status_text.config(text="Connected ✓", fg=self.green)
        elif phone_ok and service_ok:
            # Service running + phone connected but no traffic = waiting
            self.status_indicator.config(fg=self.orange)
            self.status_text.config(text="Waiting...", fg=self.orange)
        elif service_ok and not phone_ok:
            # Service running but no phone
            self.status_indicator.config(fg=self.orange)
            self.status_text.config(text="No phone", fg=self.orange)
        elif not service_ok:
            # Service stopped
            self.status_indicator.config(fg=self.red)
            self.status_text.config(text="Stopped", fg=self.red)
        else:
            # Unknown state
            self.status_indicator.config(fg=self.gray)
            self.status_text.config(text="Unknown", fg=self.gray)
        
        # Refresh logs
        self.refresh_logs()
        
        self.checking = False
        
        # Schedule next update
        self.root.after(3000, self.update_status)
    
    def refresh_logs(self):
        """Refresh log display with neon green formatting"""
        output, _ = self.run_command("tail -50 /var/log/gnirehtet.log 2>/dev/null")
        self.log_text.delete(1.0, tk.END)
        
        if output:
            lines = output.split('\n')
            filtered = []
            
            for line in lines:
                # Show only important events
                if any(keyword in line for keyword in ['Client', 'Open', 'Close', 'Starting', 'ERROR', 'WARN']):
                    # Clean up timestamp
                    if line.startswith('2026'):
                        parts = line.split(' ', 2)
                        if len(parts) >= 3:
                            time_str = parts[1].split('.')[0]  # HH:MM:SS
                            message = parts[2]
                            
                            # Simplify messages
                            if 'Client' in message and 'connected' in message:
                                filtered.append(f"[{time_str}] ✓ Phone connected to tunnel")
                            elif 'Client' in message and 'disconnected' in message:
                                filtered.append(f"[{time_str}] ✗ Phone disconnected")
                            elif 'Open' in message and ('TcpConnection' in message or 'UdpConnection' in message):
                                # Extract domain
                                try:
                                    if '->' in message:
                                        dest = message.split('->')[1].split()[0]
                                        ip_port = dest.split(':')
                                        ip = ip_port[0].strip()
                                        filtered.append(f"[{time_str}] → {ip}")
                                except:
                                    filtered.append(f"[{time_str}] → Connection")
                            elif 'Dropping invalid packet' in message:
                                filtered.append(f"[{time_str}] ⚠ Packet dropped")
                            elif 'Starting' in message:
                                filtered.append(f"[{time_str}] ▶ Service starting...")
            
            # Show last 30 lines
            display = '\n'.join(filtered[-30:])
            if display:
                self.log_text.insert(1.0, display)
            else:
                self.log_text.insert(1.0, "=== Waiting for activity ===\n\nConnect phone via USB\nEnable USB Tethering")
        else:
            self.log_text.insert(1.0, "=== No log file found ===\n\nService may not be running.\nClick START to begin.")
        
        self.log_text.see(tk.END)
    
    def log_message(self, message):
        """Add timestamped message to log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"\n[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
    
    def restart_service(self):
        """Restart service without terminal popup"""
        self.log_message("🔄 Restarting connection...")
        self.restart_btn.config(state=tk.DISABLED, text="Restarting...")
        threading.Thread(target=self._restart_thread, daemon=True).start()
    
    def _restart_thread(self):
        """Execute restart in background"""
        subprocess.run(
            ["sudo", "systemctl", "restart", "gnirehtet.service"],
            capture_output=True,
            timeout=5
        )
        time.sleep(2)
        self.log_message("✓ Restart complete. Waiting 10s...")
        self.root.after(0, lambda: self.restart_btn.config(state=tk.NORMAL, text="🔄 Restart"))
        self.root.after(1000, self.update_status)
    
    def stop_service(self):
        """Stop service without terminal popup"""
        self.log_message("⏹ Stopping service...")
        self.stop_btn.config(state=tk.DISABLED, text="Stopping...")
        threading.Thread(target=self._stop_thread, daemon=True).start()
    
    def _stop_thread(self):
        """Execute stop in background"""
        subprocess.run(
            ["sudo", "systemctl", "stop", "gnirehtet.service"],
            capture_output=True,
            timeout=5
        )
        time.sleep(1)
        self.log_message("✓ Service stopped")
        self.root.after(0, lambda: self.stop_btn.config(state=tk.NORMAL, text="⏹ Stop"))
        self.root.after(500, self.update_status)
    
    def start_service(self):
        """Start service without terminal popup"""
        self.log_message("▶ Starting service...")
        self.start_btn.config(state=tk.DISABLED, text="Starting...")
        threading.Thread(target=self._start_thread, daemon=True).start()
    
    def _start_thread(self):
        """Execute start in background"""
        subprocess.run(
            ["sudo", "systemctl", "start", "gnirehtet.service"],
            capture_output=True,
            timeout=5
        )
        time.sleep(2)
        self.log_message("✓ Service started. Waiting 10s...")
        self.root.after(0, lambda: self.start_btn.config(state=tk.NORMAL, text="▶ Start"))
        self.root.after(1000, self.update_status)

def main():
    root = tk.Tk()
    app = PhoneInternetManager(root)
    root.after(500, app.refresh_logs)
    root.mainloop()

if __name__ == "__main__":
    main()
