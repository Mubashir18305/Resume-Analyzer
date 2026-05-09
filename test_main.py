import pytest
from unittest.mock import MagicMock
import io
import main

def test_extract_text_from_pdf(mocker):
    mock_reader = mocker.patch("main.PyPDF2.PdfReader")

    mock_page1 = MagicMock()
    mock_page1.extract_text.return_value = "Page 1 text"

    mock_page2 = MagicMock()
    mock_page2.extract_text.return_value = "Page 2 text"

    mock_reader.return_value.pages = [mock_page1, mock_page2]

    dummy_file = io.BytesIO(b"dummy pdf data")
    result = main.extract_text_from_pdf(dummy_file)

    assert result == "Page 1 text\nPage 2 text\n"

def test_extract_text_from_file_txt():
    mock_file = MagicMock()
    mock_file.type = "text/plain"
    mock_file.read.return_value = b"Hello World!"

    result = main.extract_text_from_file(mock_file)

    assert result == "Hello World!"

def test_extract_text_from_file_pdf(mocker):
    mock_extract_pdf = mocker.patch("main.extract_text_from_pdf")
    mock_extract_pdf.return_value = "PDF text"

    mock_file = MagicMock()
    mock_file.type = "application/pdf"
    mock_file.read.return_value = b"PDF data"

    result = main.extract_text_from_file(mock_file)

    assert result == "PDF text"
    mock_extract_pdf.assert_called_once()

def test_analyze_resume_with_gemini(mocker):
    mock_model = mocker.patch("main.genai.GenerativeModel")
    mock_instance = mock_model.return_value
    mock_response = MagicMock()
    mock_response.text = "   Great resume!   "
    mock_instance.generate_content.return_value = mock_response

    result = main.analyze_resume_with_gemini("My resume text", "Data Scientist")

    assert result == "Great resume!"
    mock_model.assert_called_once_with("gemini-2.5-flash")
    mock_instance.generate_content.assert_called_once()

    call_args = mock_instance.generate_content.call_args[0][0]
    assert "My resume text" in call_args
    assert "Data Scientist" in call_args

def test_analyze_resume_with_gemini_no_job_role(mocker):
    mock_model = mocker.patch("main.genai.GenerativeModel")
    mock_instance = mock_model.return_value
    mock_response = MagicMock()
    mock_response.text = "Feedback"
    mock_instance.generate_content.return_value = mock_response

    result = main.analyze_resume_with_gemini("My resume text", "")

    assert result == "Feedback"
    call_args = mock_instance.generate_content.call_args[0][0]
    assert "general job applications" in call_args
