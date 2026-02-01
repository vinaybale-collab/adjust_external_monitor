# Monitor Control Tool

A lightweight Python-based tool to control external monitor brightness, contrast, and other settings via DDC/CI protocol on Windows.

## Features

- 🎛️ Control brightness and contrast from command line
- 📊 View current monitor settings
- ⚡ Lightweight (uses Python + monitorcontrol library)
- 🖥️ Works with any DDC/CI compatible external monitor
- 🔧 Interactive batch file for quick adjustments

## Requirements

- Windows OS
- Python 3.11+
- External monitor with DDC/CI support enabled
- Display cable that supports DDC/CI (HDMI, DisplayPort, DVI)

## Installation

1. Install Python dependencies:
```bash
pip install monitorcontrol
```

2. Download the tool files:
   - `monitor.py` - Main Python script
   - `monitor.bat` - Command-line wrapper
   - `adjust-monitor.bat` - Interactive adjustment tool

3. (Optional) Add to PATH for global access:
   - Add the tool directory to your system PATH
   - Then run `monitor` from anywhere

## Usage

### Command Line

```bash
# List all monitors and current settings
python monitor.py list

# Get detailed information
python monitor.py info

# Set brightness (0-100)
python monitor.py brightness 70

# Set contrast (0-100)
python monitor.py contrast 50

# Get current brightness
python monitor.py brightness

# Get current contrast
python monitor.py contrast
```

### Using Batch Wrapper

```bash
# Same commands, shorter syntax
monitor list
monitor brightness 70
monitor contrast 50
```

### Interactive Mode

Double-click `adjust-monitor.bat` to launch interactive mode:
- Enter brightness value when prompted
- Enter contrast value when prompted
- Settings apply immediately

## Troubleshooting

**No monitors detected:**
1. Check that DDC/CI is enabled in your monitor's OSD menu (usually under Settings → System)
2. Try a different cable (HDMI or DisplayPort work best)
3. Run Command Prompt as Administrator
4. Restart your computer after enabling DDC/CI

**"Unable to read" errors:**
- Some monitors don't support certain commands
- Monitor 0 is typically your laptop screen (doesn't support DDC/CI)
- Monitor 1+ are external monitors

**Changes don't apply:**
- Verify you're targeting the correct monitor index (run `monitor list`)
- Some monitors have DDC/CI disabled by default
- Check cable quality (cheap adapters may not support DDC/CI)

## How It Works

Uses DDC/CI (Display Data Channel Command Interface) protocol to send commands to your monitor over the existing display cable. No additional hardware needed.

## Desktop Shortcut

The included shortcut allows you to:
1. Double-click the desktop icon
2. Enter brightness and contrast values
3. Apply immediately to your external monitor

## Credits

Built using:
- [monitorcontrol](https://github.com/newAM/monitorcontrol) - Python DDC/CI library
- Developed with Claude Code

## License

MIT License - Free to use and modify
