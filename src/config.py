import json
import os
from pathlib import Path

CONFIG_FILE = Path("config.json")

# Common Key Names Reference:
# "left windows", "right windows", "menu" (context menu), "alt", "ctrl", "shift"
# "tab", "esc", "backspace", "enter", "space", "caps lock"
# "f1" ... "f12", "print screen", "insert", "delete", "home", "end", "page up", "page down"
# "up", "down", "left", "right" (arrow keys)
# "volume mute", "volume down", "volume up"
# NOTE: The "Fn" key itself cannot be blocked as it is a hardware key not seen by Windows.
# Instead, block the resulting key (e.g., "volume up" or "f1").

DEFAULT_CONFIG = {
    "blocked_keys": [
        "left windows", "right windows", "alt", "tab",
        "f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8", "f9", "f10", "f11", "f12",
        "menu" # Context menu key (often labeled 'application' or 'apps')
    ],
    "is_enabled": False, # Persist state: if it was blocking when closed/crashed, restore it.
    "unlock_sequence": ["ctrl", "alt", "l"]
}

def load_config():
    if not CONFIG_FILE.exists():
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG
    
    try:
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return DEFAULT_CONFIG

def save_config(config):
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(config, f, indent=4)
    except OSError as e:
        print(f"Error saving config: {e}")

def get_blocked_keys():
    return load_config().get("blocked_keys", DEFAULT_CONFIG["blocked_keys"])

def is_enabled():
    return load_config().get("is_enabled", False)

def set_enabled(enabled: bool):
    config = load_config()
    config["is_enabled"] = enabled
    save_config(config)
