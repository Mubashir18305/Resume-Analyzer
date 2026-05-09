import pytest
import sys
from unittest.mock import patch, MagicMock

def test_main_logic_empty_file():
    if 'main' in sys.modules:
        del sys.modules['main']

    mock_file = MagicMock()
    mock_file.type = "text/plain"
    mock_file.read.return_value = b"   \n  "

    with patch('streamlit.button', return_value=True), \
         patch('streamlit.file_uploader', return_value=mock_file), \
         patch('streamlit.error') as mock_error, \
         patch('streamlit.stop', side_effect=SystemExit) as mock_stop, \
         patch('google.generativeai.configure'):

        try:
            import main
        except SystemExit:
            pass

        mock_error.assert_called_with("⚠️ File does not contain any text content.")
        mock_stop.assert_called_once()
