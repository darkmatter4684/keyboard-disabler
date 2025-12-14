# Keyboard Disabler

A Python application designed for Windows 11 to temporarily disable specific keyboard keys (e.g., `Win`, `Alt`, `Tab`, `F-keys`, etc.). This is particularly useful for preventing accidental interruptions during full-screen applications or games, such as when letting a young child interact with the computer.

## Features

- **Configurable Key Blocking**: Easily specify which keys to disable via a JSON configuration file.
- **Unlock Sequence**: Re-enable keyboard input using a customizable key combination (default: `Ctrl` + `Alt` + `L`).
- **System Tray Integration**: A non-intrusive system tray icon allows you to:
    - Toggle the blocking status (Enable/Disable).
    - Exit the application.
- **Admin Privilege Management**: Automatically requests the necessary administrator privileges required to intercept low-level keyboard hooks.
- **State Persistence**: Remembers the blocking state (enabled/disabled) between sessions.
- **Auto-Startup**: capability to configure the application to run automatically on Windows startup.
- **Robustness**: Handles system events and potential crashes by attempting to restore the last known state.

## Requirements

- **OS**: Windows 11 (tested on 23H2)
- **Python**: 3.11+
- **Package Manager**: [uv](https://github.com/astral-sh/uv) (recommended)

## Installation

1.  Clone the repository.
2.  Ensure you have `uv` installed.
3.  Install dependencies:
    ```bash
    uv sync
    ```
    Or if using standard pip:
    ```bash
    pip install .
    ```

## Usage

1.  Run the application:
    ```bash
    uv run main.py
    ```
    *Note: The application will prompt for Administrator privileges if not already running as admin.*

2.  **System Tray**: Look for the keyboard icon in your system tray.
    *   **Right-click** to see the menu.
    *   **Double-click** (if implemented) or use the menu to toggle protection.

3.  **Unlock**: If the keyboard is locked and you cannot use the mouse, press the configured unlock sequence (Default: `Ctrl` + `Alt` + `L`) to disable the blocker.

## Configuration

Modify `config.json` in the root directory to customize the behavior.

```json
{
    "blocked_keys": [
        "left windows",
        "right windows",
        "alt",
        "tab",
        "f1",
        "f2",
        "ctrl",
        ...
    ],
    "is_enabled": false,
    "unlock_sequence": [
        "ctrl",
        "alt",
        "l"
    ]
}
```

*   `blocked_keys`: List of keys to suppress.
*   `unlock_sequence`: The combination of keys to press simultaneously to turn off blocking.
*   `is_enabled`: Internal state tracker (can be set to `true` to start enabled).

## Development

The project structure is organized as follows:

*   `main.py`: Entry point, handles admin privilege elevation.
*   `src/blocker.py`: Implements the low-level keyboard hook using `keyboard` library.
*   `src/tray_app.py`: Manages the system tray icon and user interaction.
*   `src/config.py`: Handles configuration loading and saving.
*   `src/startup.py`: Utilities for managing Windows startup registry keys.
