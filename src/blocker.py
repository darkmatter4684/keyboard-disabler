import keyboard
from src import config


def start_blocking():
    """
    Blocks all keys defined in the configuration.
    """
    # Ensure we start fresh to avoid duplicate hooks if called multiple times
    stop_blocking(clear_hotkeys=False)
    
    keys = config.get_blocked_keys()
    print(f"Blocking keys: {keys}")
    for key in keys:
        try:
            # suppress=True prevents the event from propagating to other apps
            keyboard.block_key(key)
        except ValueError as e:
            print(f"Error blocking key '{key}': {e}")
    
    # Update state
    config.set_enabled(True)
    print("Protection ENABLED.")

def stop_blocking(clear_hotkeys=True):
    """
    Unblocks all currently blocked keys.
    """
    print("Unblocking all keys...")
    # unhook_all removes everything including our hotkeys
    keyboard.unhook_all()
    
    # Update state
    config.set_enabled(False)
    print("Protection DISABLED.")
    
    if not clear_hotkeys:
        # If we are just refreshing or stopping blocking but want to keep the app running with hotkey
        setup_unlock_hotkey()

def toggle_blocking():
    if is_blocking():
        stop_blocking(clear_hotkeys=False) # Keep hotkey active
    else:
        start_blocking()

def setup_unlock_hotkey():
    """
    Registers the unlock/toggle hotkey.
    Should be called at app startup and after unhook_all.
    """
    seq = config.load_config().get("unlock_sequence", ["ctrl", "alt", "l"])
    hotkey_str = "+".join(seq)
    try:
        # We use a lambda to trigger the toggle
        # suppress=False so it doesn't eat the input if we are in unblocked mode 
        # (though if blocked, the constituents might be blocked, we'll see)
        keyboard.add_hotkey(hotkey_str, toggle_blocking, suppress=True, trigger_on_release=True)
        print(f"Registered unlock hotkey: {hotkey_str}")
    except ValueError as e:
        print(f"Error registering hotkey {hotkey_str}: {e}")

def reload_config():
    """
    Reloads the configuration and re-applies hooks/hotkeys.
    """
    print("Reloading configuration...")
    if is_blocking():
        # If blocking, restart blocking to Apply new keys and new hotkey
        start_blocking()
    else:
        # If not blocking, just refresh the hotkey
        stop_blocking(clear_hotkeys=False)

def is_blocking():
    return config.is_enabled()
