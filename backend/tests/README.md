# Backend Tests

This directory contains unit and integration tests for the backend API.

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_api.py

# Run with verbose output
pytest -v
```

## Test Structure

- `test_api.py` - API endpoint tests
- `test_processor.py` - Document processor tests
- `test_validators.py` - Validator tests

## Test Coverage

Current test coverage includes:
- Health check endpoints
- API authentication
- Document processing
- Text validation
- Entity extraction
- Search validation

## Adding New Tests

1. Create test file in `tests/` directory
2. Name it `test_*.py` or `*_test.py`
3. Write test functions with `test_` prefix
4. Use pytest fixtures for setup/teardown

## Example Test

```python
import pytest

def test_example():
    """Test description."""
    # Arrange
    expected = 2
    
    # Act
    result = 1 + 1
    
    # Assert
    assert result == expected
```
