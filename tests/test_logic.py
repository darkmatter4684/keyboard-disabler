import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Adjust path to find src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src import blocker, config, startup

class TestKeyboardDisabler(unittest.TestCase):
    
    @patch('src.blocker.keyboard')
    @patch('src.blocker.config')
    def test_start_blocking(self, mock_config, mock_keyboard):
        # Setup
        mock_config.get_blocked_keys.return_value = ['a', 'b']
        
        # Act
        blocker.start_blocking()
        
        # Assert
        mock_keyboard.block_key.assert_any_call('a')
        mock_keyboard.block_key.assert_any_call('b')
        mock_config.set_enabled.assert_called_with(True)

    @patch('src.blocker.keyboard')
    @patch('src.blocker.config')
    def test_stop_blocking(self, mock_config, mock_keyboard):
        # Act
        blocker.stop_blocking()
        
        # Assert
        mock_keyboard.unhook_all.assert_called_once()
        mock_config.set_enabled.assert_called_with(False)
        # Check if hotkey setup was called (it calls setup_unlock_hotkey if clear_hotkeys=False, default is True)
        
    @patch('src.blocker.keyboard')
    @patch('src.blocker.config')
    def test_setup_unlock_hotkey(self, mock_config, mock_keyboard):
        # Setup
        mock_config.load_config.return_value = {"unlock_sequence": ["ctrl", "alt", "l"]}
        
        # Act
        blocker.setup_unlock_hotkey()
        
        # Assert
        # hotkey string should be "ctrl+alt+l"
        mock_keyboard.add_hotkey.assert_called()
        args, kwargs = mock_keyboard.add_hotkey.call_args
        self.assertEqual(args[0], "ctrl+alt+l")
        self.assertTrue(kwargs['suppress'])

    @patch('src.startup.winreg')
    def test_startup_add(self, mock_winreg):
        # Setup
        mock_key = MagicMock()
        mock_winreg.OpenKey.return_value = mock_key
        
        # Act
        result = startup.add_to_startup()
        
        # Assert
        self.assertTrue(result)
        mock_winreg.SetValueEx.assert_called()
        mock_winreg.CloseKey.assert_called_with(mock_key)

if __name__ == '__main__':
    unittest.main()
