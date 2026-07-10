import pytest
from app.utils.validators import DocumentValidator, SearchValidator, AnalysisValidator

def test_document_validator_filename():
    """Test document filename validation."""
    assert DocumentValidator.validate_filename("document.pdf")
    assert DocumentValidator.validate_filename("report.docx")
    assert DocumentValidator.validate_filename("notes.txt")
    assert not DocumentValidator.validate_filename("script.exe")
    assert not DocumentValidator.validate_filename("")

def test_document_validator_file_size():
    """Test file size validation."""
    assert DocumentValidator.validate_file_size(1024 * 1024)  # 1MB
    assert DocumentValidator.validate_file_size(50 * 1024 * 1024)  # 50MB
    assert not DocumentValidator.validate_file_size(0)
    assert not DocumentValidator.validate_file_size(500 * 1024 * 1024)  # 500MB (likely too large)

def test_search_validator_query():
    """Test search query validation."""
    assert SearchValidator.validate_search_query("valid search query")
    assert SearchValidator.validate_search_query("a" * 100)
    assert not SearchValidator.validate_search_query("")
    assert not SearchValidator.validate_search_query("a")

def test_search_validator_top_k():
    """Test top_k validation."""
    assert SearchValidator.validate_top_k(5)
    assert SearchValidator.validate_top_k(50)
    assert not SearchValidator.validate_top_k(0)
    assert not SearchValidator.validate_top_k(200)

def test_analysis_validator_type():
    """Test analysis type validation."""
    assert AnalysisValidator.validate_analysis_type("conflict")
    assert AnalysisValidator.validate_analysis_type("summary")
    assert AnalysisValidator.validate_analysis_type("recommendation")
    assert not AnalysisValidator.validate_analysis_type("invalid")
