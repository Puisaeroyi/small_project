import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.database import init_db, Base, engine


@pytest.fixture
def client():
    """Create a test client"""
    # Initialize test database
    init_db()
    return TestClient(app)


@pytest.fixture
def valid_form_data():
    """Fixture providing valid form data"""
    return {
        "handover_datetime": "2024-01-15T14:00:00",
        "shift": "afternoon",
        "outgoing_operator": "John Doe",
        "incoming_operator": "Jane Smith",
        "vms_status": "Normal",
        "cameras_online": 50,
        "cameras_offline": 2,
        "cameras_with_issues": "Camera 5, Camera 12",
        "network_status": "Stable",
        "incidents": [
            {
                "id": "INC-001",
                "description": "Power outage in Zone A",
                "priority": "High",
                "status": "Open"
            }
        ],
        "client_directives": [
            {
                "client": "ACME Corp",
                "request_details": "Monthly security report",
                "due_by": "2024-01-20",
                "status": "In Progress"
            }
        ],
        "scheduled_tasks": "System backup at 2 AM",
        "reports_pending": "Weekly incident summary",
        "other_tasks": "Update camera firmware",
        "special_events": "Planned maintenance on Sunday",
        "safety_concerns": "None",
        "outgoing_notes": "All systems operational",
        "incoming_notes": "Acknowledged",
        "outgoing_signature": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "incoming_signature": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
    }


def test_health_check(client):
    """Test health check endpoint"""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "service" in data


def test_api_root(client):
    """Test API root endpoint"""
    response = client.get("/api")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "endpoints" in data


def test_generate_pdf_success(client, valid_form_data):
    """Test successful PDF generation"""
    response = client.post("/api/generate-pdf", json=valid_form_data)

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"
    assert "Content-Disposition" in response.headers
    assert "shift_handover" in response.headers["Content-Disposition"]
    assert len(response.content) > 0
    # Verify it's a PDF
    assert response.content[:4] == b'%PDF'


def test_generate_pdf_invalid_shift(client, valid_form_data):
    """Test PDF generation with invalid shift"""
    invalid_data = valid_form_data.copy()
    invalid_data["shift"] = "invalid_shift"

    response = client.post("/api/generate-pdf", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_generate_pdf_missing_required_field(client, valid_form_data):
    """Test PDF generation with missing required field"""
    invalid_data = valid_form_data.copy()
    del invalid_data["outgoing_operator"]

    response = client.post("/api/generate-pdf", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_generate_pdf_invalid_signature(client, valid_form_data):
    """Test PDF generation with invalid signature format"""
    invalid_data = valid_form_data.copy()
    invalid_data["outgoing_signature"] = "not_a_valid_signature"

    response = client.post("/api/generate-pdf", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_save_draft_success(client, valid_form_data):
    """Test successful draft save"""
    response = client.post("/api/save-draft", json=valid_form_data)

    assert response.status_code == 200
    data = response.json()
    assert "draft_id" in data
    assert "message" in data
    assert data["message"] == "Draft saved successfully"
    assert isinstance(data["draft_id"], int)
    assert data["draft_id"] > 0


def test_load_draft_success(client, valid_form_data):
    """Test successful draft load"""
    # First save a draft
    save_response = client.post("/api/save-draft", json=valid_form_data)
    draft_id = save_response.json()["draft_id"]

    # Then load it
    load_response = client.get(f"/api/load-draft/{draft_id}")

    assert load_response.status_code == 200
    loaded_data = load_response.json()
    assert loaded_data["handover_datetime"] == valid_form_data["handover_datetime"]
    assert loaded_data["outgoing_operator"] == valid_form_data["outgoing_operator"]


def test_load_draft_not_found(client):
    """Test loading non-existent draft"""
    response = client.get("/api/load-draft/99999")

    assert response.status_code == 404
    data = response.json()
    assert "detail" in data
    assert "not found" in data["detail"].lower()


def test_list_drafts(client, valid_form_data):
    """Test listing all drafts"""
    # Save some drafts first
    client.post("/api/save-draft", json=valid_form_data)
    client.post("/api/save-draft", json=valid_form_data)

    response = client.get("/api/drafts")

    assert response.status_code == 200
    data = response.json()
    assert "drafts" in data
    assert isinstance(data["drafts"], list)
    assert len(data["drafts"]) >= 2


def test_generate_pdf_with_empty_incidents(client, valid_form_data):
    """Test PDF generation with no incidents"""
    data = valid_form_data.copy()
    data["incidents"] = []

    response = client.post("/api/generate-pdf", json=data)

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"


def test_generate_pdf_with_multiple_incidents(client, valid_form_data):
    """Test PDF generation with multiple incidents"""
    data = valid_form_data.copy()
    data["incidents"] = [
        {
            "id": f"INC-{i:03d}",
            "description": f"Test incident {i}",
            "priority": "Medium",
            "status": "Open"
        }
        for i in range(1, 11)
    ]

    response = client.post("/api/generate-pdf", json=data)

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"


def test_generate_pdf_all_shifts(client, valid_form_data):
    """Test PDF generation for all shift types"""
    shifts = ["morning", "afternoon", "night"]

    for shift in shifts:
        data = valid_form_data.copy()
        data["shift"] = shift

        response = client.post("/api/generate-pdf", json=data)

        assert response.status_code == 200
        assert response.headers["content-type"] == "application/pdf"


def test_generate_pdf_minimal_data(client):
    """Test PDF generation with only required fields"""
    minimal_data = {
        "handover_datetime": "2024-01-15T14:00:00",
        "shift": "morning",
        "outgoing_operator": "John",
        "incoming_operator": "Jane",
        "vms_status": "Normal",
        "network_status": "Stable",
        "outgoing_signature": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "incoming_signature": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
    }

    response = client.post("/api/generate-pdf", json=minimal_data)

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"


def test_root_endpoint(client):
    """Test root endpoint"""
    response = client.get("/")

    assert response.status_code == 200
    # Should either return HTML or JSON
    assert response.headers["content-type"] in [
        "text/html; charset=utf-8",
        "application/json"
    ]
