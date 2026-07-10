import pytest
from app.utils.document_processor import DocumentProcessor

def test_document_processor_init():
    """Test DocumentProcessor initialization."""
    processor = DocumentProcessor()
    assert processor.supported_types == ["pdf", "docx", "txt", "pptx"]

def test_chunk_text():
    """Test text chunking."""
    processor = DocumentProcessor()
    text = "This is a test. " * 100  # Create longer text
    chunks = processor.chunk_text(text, chunk_size=100, chunk_overlap=10)
    assert len(chunks) > 0
    assert all(isinstance(chunk, str) for chunk in chunks)

def test_clean_text():
    """Test text cleaning."""
    processor = DocumentProcessor()
    dirty_text = "This  is   a   \n\n  test  \n  text"
    clean = processor.clean_text(dirty_text)
    assert "  " not in clean
    assert clean == clean.strip()

def test_validate_text():
    """Test text validation."""
    processor = DocumentProcessor()
    assert processor.validate_text("Valid text with enough content")
    assert not processor.validate_text("")
    assert not processor.validate_text("\n\n")

def test_extract_entities():
    """Test entity extraction."""
    processor = DocumentProcessor()
    text = "Contact us at info@example.com or call 555-123-4567"
    entities = processor.extract_entities(text)
    assert len(entities) > 0
    assert any(e["type"] == "EMAIL" for e in entities)
    assert any(e["type"] == "PHONE" for e in entities)
