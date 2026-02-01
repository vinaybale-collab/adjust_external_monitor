#!/usr/bin/env python3
"""
Simple CLI tool to control external monitor brightness, contrast, and other settings via DDC/CI
Usage:
    python monitor.py list                          # Show all monitors
    python monitor.py brightness [value]            # Get or set brightness (0-100)
    python monitor.py contrast [value]              # Get or set contrast (0-100)
    python monitor.py info                          # Show current settings
    python monitor.py set <setting> <value>         # Set any VCP code directly
"""

import sys
from monitorcontrol import get_monitors, InputSource

def list_monitors():
    """List all detected monitors"""
    monitors = list(get_monitors())
    if not monitors:
        print("No DDC/CI compatible monitors found.")
        print("\nTroubleshooting:")
        print("1. Check that DDC/CI is enabled in your monitor's OSD menu")
        print("2. Try a different cable (HDMI/DisplayPort)")
        print("3. Run as administrator")
        return

    for i, monitor in enumerate(monitors):
        print(f"\nMonitor {i}:")
        with monitor:
            try:
                print(f"  Brightness: {monitor.get_luminance()}%")
            except:
                print(f"  Brightness: Unable to read")
            try:
                print(f"  Contrast: {monitor.get_contrast()}%")
            except:
                print(f"  Contrast: Unable to read")

def show_info():
    """Show detailed info for all monitors"""
    monitors = list(get_monitors())
    if not monitors:
        print("No monitors found")
        return

    for i, monitor in enumerate(monitors):
        print(f"\n{'='*50}")
        print(f"Monitor {i}")
        print(f"{'='*50}")
        with monitor:
            settings = {
                "Brightness": lambda: monitor.get_luminance(),
                "Contrast": lambda: monitor.get_contrast(),
                "Power Mode": lambda: monitor.get_power_mode(),
            }

            for name, getter in settings.items():
                try:
                    value = getter()
                    print(f"  {name:20s}: {value}")
                except Exception as e:
                    print(f"  {name:20s}: Unable to read")

def set_brightness(value, monitor_index=1):
    """Set brightness (0-100)"""
    monitors = list(get_monitors())
    if not monitors:
        print("No monitors found")
        return

    if monitor_index >= len(monitors):
        print(f"Monitor {monitor_index} not found")
        return

    with monitors[monitor_index] as monitor:
        monitor.set_luminance(int(value))
        print(f"Brightness set to {value}%")

def get_brightness(monitor_index=1):
    """Get current brightness"""
    monitors = list(get_monitors())
    if not monitors:
        print("No monitors found")
        return

    if monitor_index >= len(monitors):
        print(f"Monitor {monitor_index} not found")
        return

    with monitors[monitor_index] as monitor:
        brightness = monitor.get_luminance()
        print(f"Current brightness: {brightness}%")

def set_contrast(value, monitor_index=1):
    """Set contrast (0-100)"""
    monitors = list(get_monitors())
    if not monitors:
        print("No monitors found")
        return

    if monitor_index >= len(monitors):
        print(f"Monitor {monitor_index} not found")
        return

    with monitors[monitor_index] as monitor:
        monitor.set_contrast(int(value))
        print(f"Contrast set to {value}%")

def get_contrast(monitor_index=1):
    """Get current contrast"""
    monitors = list(get_monitors())
    if not monitors:
        print("No monitors found")
        return

    if monitor_index >= len(monitors):
        print(f"Monitor {monitor_index} not found")
        return

    with monitors[monitor_index] as monitor:
        contrast = monitor.get_contrast()
        print(f"Current contrast: {contrast}%")

def show_help():
    """Show usage information"""
    print(__doc__)
    print("\nExamples:")
    print("  python monitor.py list")
    print("  python monitor.py brightness 70")
    print("  python monitor.py contrast 50")
    print("  python monitor.py info")

def main():
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1].lower()

    if command in ['help', '-h', '--help']:
        show_help()
    elif command == 'list':
        list_monitors()
    elif command == 'info':
        show_info()
    elif command == 'brightness':
        if len(sys.argv) >= 3:
            set_brightness(sys.argv[2])
        else:
            get_brightness()
    elif command == 'contrast':
        if len(sys.argv) >= 3:
            set_contrast(sys.argv[2])
        else:
            get_contrast()
    else:
        print(f"Unknown command: {command}")
        show_help()

if __name__ == "__main__":
    main()
