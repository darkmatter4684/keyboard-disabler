import pystray
from PIL import Image, ImageDraw
from src import blocker, startup, config
import threading

stop_event = threading.Event()

def create_image(width, height, color1, color2):
    image = Image.new('RGB', (width, height), color1)
    dc = ImageDraw.Draw(image)
    dc.rectangle(
        (width // 2, 0, width, height // 2),
        fill=color2)
    dc.rectangle(
        (0, height // 2, width // 2, height),
        fill=color2)
    return image

def create_icon_image(active):
    # Green check-ish or Red stop-ish?
    # Active = Protection ON (Keys blocked) -> Green (Safe for kid)
    # Inactive = Protection OFF (Keys work) -> Grey/Red (Unsafe/Normal)
    color = "green" if active else "grey"
    return create_image(64, 64, color, "white")

def on_toggle(icon, item):
    blocker.toggle_blocking()
    update_icon(icon)

def on_startup_toggle(icon, item):
    if startup.is_set_to_run_at_startup():
        startup.remove_from_startup()
    else:
        startup.add_to_startup()

def on_exit(icon, item):
    blocker.stop_blocking(clear_hotkeys=True)
    stop_event.set()
    icon.stop()

def get_menu():
    is_protected = blocker.is_blocking()
    run_at_startup = startup.is_set_to_run_at_startup()
    
    return pystray.Menu(
        pystray.MenuItem(
            'Keep Blocking (Safe Mode)' if is_protected else 'Enable Blocking',
            on_toggle,
            checked=lambda item: is_protected
        ),
        pystray.MenuItem('Reload Settings', lambda icon, item: blocker.reload_config()),
        pystray.MenuItem(
            'Run at Startup',
            on_startup_toggle,
            checked=lambda item: run_at_startup
        ),
        pystray.MenuItem('Exit', on_exit)
    )

def update_icon(icon):
    is_protected = blocker.is_blocking()
    icon.icon = create_icon_image(is_protected)
    # Trigger menu update functionality if supported or needed? 
    # checking lambda in get_menu acts dynamic but menu object might need recreation or pystray handles it.
    # Pystray menus are usually static unless updated.
    # To refresh the Checked status in the menu, we might need to update the menu object?
    # Actually pystray 'checked' callback is evaluated when menu is shown.

def run_tray():
    # Initial state
    if config.is_enabled():
        blocker.start_blocking()
    else:
        # Just register hotkeys
        blocker.setup_unlock_hotkey()

    icon = pystray.Icon(
        "KeyboardDisabler",
        create_icon_image(blocker.is_blocking()),
        "Keyboard Disabler",
        menu=get_menu()
    )
    
    # We need a way to update the icon from the blocker if the hotkey changes it.
    # This is tricky because pystray blocks main thread. 
    # But hotkey is a separate thread/callback.
    # We can use a periodic check or callback.
    
    # Simplest way: Hotkey calls toggler.
    # We need the icon instance to update it.
    # Let's start the icon. 
    # While running, we can use icon.update_menu() but `icon.run()` is blocking.
    # `icon.run_detached()`? No, setup param.
    
    # We'll set a global reference or pass it.
    
    def background_monitor(icon):
        icon.visible = True
        last_state = blocker.is_blocking()
        while not stop_event.is_set():
            current_state = blocker.is_blocking()
            if current_state != last_state:
                icon.icon = create_icon_image(current_state)
                last_state = current_state
            
            # Wait for stop event or timeout
            stop_event.wait(0.5)

    icon.run(setup=background_monitor)

if __name__ == "__main__":
    run_tray()
