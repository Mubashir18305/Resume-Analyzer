import pytest
from unittest.mock import patch, MagicMock
from main import analyze_resume_with_gemini

@patch("main.genai.GenerativeModel")
def test_analyze_resume_with_gemini_with_role(mock_model_class):
    # Setup mock
    mock_model_instance = MagicMock()
    mock_response = MagicMock()
    mock_response.text = "This is a great resume.\n- Improve formatting.\n- Add ATS keywords."
    mock_model_instance.generate_content.return_value = mock_response
    mock_model_class.return_value = mock_model_instance

    # Call function
    resume_text = "Experienced Software Engineer"
    job_role = "Senior Developer"
    result = analyze_resume_with_gemini(resume_text, job_role)

    # Verify
    mock_model_class.assert_called_once_with("gemini-2.5-flash")
    mock_model_instance.generate_content.assert_called_once()

    # Check if job role is in the prompt
    call_args = mock_model_instance.generate_content.call_args[0][0]
    assert "Senior Developer" in call_args
    assert "Experienced Software Engineer" in call_args

    assert result == "This is a great resume.\n- Improve formatting.\n- Add ATS keywords."

@patch("main.genai.GenerativeModel")
def test_analyze_resume_with_gemini_without_role(mock_model_class):
    # Setup mock
    mock_model_instance = MagicMock()
    mock_response = MagicMock()
    mock_response.text = "Good generic resume."
    mock_model_instance.generate_content.return_value = mock_response
    mock_model_class.return_value = mock_model_instance

    # Call function
    resume_text = "General Manager"
    job_role = ""
    result = analyze_resume_with_gemini(resume_text, job_role)

    # Verify
    mock_model_class.assert_called_once_with("gemini-2.5-flash")
    mock_model_instance.generate_content.assert_called_once()

    # Check if general fallback is in the prompt
    call_args = mock_model_instance.generate_content.call_args[0][0]
    assert "general job applications" in call_args
    assert "General Manager" in call_args

    assert result == "Good generic resume."

@patch("main.genai.GenerativeModel")
def test_analyze_resume_with_gemini_api_error(mock_model_class):
    # Setup mock to raise an exception
    mock_model_instance = MagicMock()
    mock_model_instance.generate_content.side_effect = Exception("API rate limit exceeded")
    mock_model_class.return_value = mock_model_instance

    # Call function and expect exception
    with pytest.raises(Exception, match="API rate limit exceeded"):
        analyze_resume_with_gemini("Test resume text", "Tester")
