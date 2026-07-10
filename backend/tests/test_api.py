import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_root_endpoint():
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "version" in data

def test_documents_list_unauthorized():
    """Test documents list without authentication."""
    response = client.get("/api/documents")
    assert response.status_code == 403  # Forbidden - no auth

def test_search_unauthorized():
    """Test search without authentication."""
    response = client.post("/api/search", json={"query": "test"})
    assert response.status_code == 403
