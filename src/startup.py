import sys
import winreg
from pathlib import Path

APP_NAME = "KeyboardDisabler"
KEY_PATH = r"Software\Microsoft\Windows\CurrentVersion\Run"

def add_to_startup():
    """
    Adds the current application to the Windows startup registry.
    """
    exe_path = sys.executable
    script_path = str(Path(sys.argv[0]).resolve())
    
    # If running as a script, we use python.exe <script>
    # If running as a frozen exe (e.g. pyinstaller), sys.executable is the app
    
    if getattr(sys, 'frozen', False):
        command = f'"{sys.executable}"'
    else:
        # Assuming we are running from source via python
        # We need to make sure we run the main.py
        # But wait, sys.argv[0] might be just 'main.py' or full path
        main_script = Path(sys.argv[0]).resolve()
        # Ensure we point to the launch command
        # Ideally, we should register the 'uv run' command or python
        # For simplicity in this dev environment, let's point to python.exe running main.py
        # However, for the final "deployment", user might want a standalone exe or similar.
        # Given "Environment Details: Python 3.11", we'll assume python execution.
        
        # Better: use the 'uv run' wrapper or just python if venv is active?
        # Let's use the current python executable and the Absolute path to main.py
        # And adding 'w' to pythonw.exe if we want to hide console, but for now standard python
        
        # NOTE: To hide console, we usually use pythonw.exe.
        
        command = f'"{sys.executable}" "{main_script}"'

    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, KEY_PATH, 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, APP_NAME, 0, winreg.REG_SZ, command)
        winreg.CloseKey(key)
        return True
    except OSError as e:
        print(f"Error adding to startup: {e}")
        return False

def remove_from_startup():
    """
    Removes the application from the Windows startup registry.
    """
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, KEY_PATH, 0, winreg.KEY_SET_VALUE)
        winreg.DeleteValue(key, APP_NAME)
        winreg.CloseKey(key)
        return True
    except OSError as e:
        # It might not exist
        print(f"Error removing from startup (might not be present): {e}")
        return False

def is_set_to_run_at_startup():
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, KEY_PATH, 0, winreg.KEY_READ)
        value, _ = winreg.QueryValueEx(key, APP_NAME)
        winreg.CloseKey(key)
        return True
    except OSError:
        return False
