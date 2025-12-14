import sys
import ctypes
import os
from src import tray_app

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def main():
    if is_admin():
        print("Starting Keyboard Disabler with Admin Privileges...")
        tray_app.run_tray()
    else:
        print("Requesting Admin Privileges...")
        # Re-run the program with admin rights
        # sys.argv[0] is the script path
        # params: None, "runas", python_exe, script_and_args, cwd, show_cmd
        
        # If running as script
        script = os.path.abspath(sys.argv[0])
        params = f'"{script}"'
        
        # If frozen (pyinstaller)
        if getattr(sys, 'frozen', False):
            ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, None, None, 1)
        else:
            ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, None, 1)
        
        sys.exit()

if __name__ == "__main__":
    main()
