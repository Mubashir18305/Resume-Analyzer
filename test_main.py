import pytest
from unittest.mock import MagicMock
import io
from main import extract_text_from_file

def test_extract_text_from_file_txt():
    # Arrange
    mock_file = MagicMock()
    mock_file.type = "text/plain"
    mock_file.read.return_value = b"Hello, this is a text file."

    # Act
    result = extract_text_from_file(mock_file)

    # Assert
    assert result == "Hello, this is a text file."
    mock_file.read.assert_called_once()

def test_extract_text_from_file_pdf(mocker):
    # Arrange
    mock_file = MagicMock()
    mock_file.type = "application/pdf"
    mock_file.read.return_value = b"mock pdf bytes"

    mock_extract_pdf = mocker.patch("main.extract_text_from_pdf", return_value="Extracted PDF text")

    # Act
    result = extract_text_from_file(mock_file)

    # Assert
    assert result == "Extracted PDF text"
    mock_file.read.assert_called_once()
    mock_extract_pdf.assert_called_once()
    # verify it was called with a BytesIO object containing the right bytes
    called_arg = mock_extract_pdf.call_args[0][0]
    assert isinstance(called_arg, io.BytesIO)
    assert called_arg.read() == b"mock pdf bytes"

def test_extract_text_from_file_empty_txt():
    # Arrange
    mock_file = MagicMock()
    mock_file.type = "text/plain"
    mock_file.read.return_value = b""

    # Act
    result = extract_text_from_file(mock_file)

    # Assert
    assert result == ""
    mock_file.read.assert_called_once()
