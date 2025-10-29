import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from backend.models.form_model import HandoverForm, SystemStatus, NetworkStatus, Incident, ClientDirective
from backend.services.pdf_service import generate_pdf


def get_valid_form_data():
    """Helper function to create valid form data"""
    return {
        "handover_datetime": "2024-01-15T14:00:00",
        "shift": "afternoon",
        "outgoing_operator": "John Doe",
        "incoming_operator": "Jane Smith",
        "vms_status": SystemStatus.NORMAL,
        "cameras_online": 50,
        "cameras_offline": 2,
        "cameras_with_issues": "Camera 5, Camera 12",
        "network_status": NetworkStatus.STABLE,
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


def test_generate_pdf_with_valid_data():
    """Test PDF generation with valid form data"""
    form_data = get_valid_form_data()
    form = HandoverForm(**form_data)

    pdf_bytes = generate_pdf(form)

    assert pdf_bytes is not None
    assert isinstance(pdf_bytes, bytes)
    assert len(pdf_bytes) > 0
    # PDF files start with %PDF
    assert pdf_bytes[:4] == b'%PDF'


def test_generate_pdf_with_empty_incidents():
    """Test PDF generation with no incidents"""
    form_data = get_valid_form_data()
    form_data["incidents"] = []
    form = HandoverForm(**form_data)

    pdf_bytes = generate_pdf(form)

    assert pdf_bytes is not None
    assert isinstance(pdf_bytes, bytes)
    assert len(pdf_bytes) > 0


def test_generate_pdf_with_empty_directives():
    """Test PDF generation with no client directives"""
    form_data = get_valid_form_data()
    form_data["client_directives"] = []
    form = HandoverForm(**form_data)

    pdf_bytes = generate_pdf(form)

    assert pdf_bytes is not None
    assert isinstance(pdf_bytes, bytes)
    assert len(pdf_bytes) > 0


def test_generate_pdf_with_multiple_incidents():
    """Test PDF generation with multiple incidents"""
    form_data = get_valid_form_data()
    form_data["incidents"] = [
        {
            "id": f"INC-{i:03d}",
            "description": f"Test incident {i}",
            "priority": "Medium",
            "status": "Open"
        }
        for i in range(1, 6)
    ]
    form = HandoverForm(**form_data)

    pdf_bytes = generate_pdf(form)

    assert pdf_bytes is not None
    assert isinstance(pdf_bytes, bytes)
    assert len(pdf_bytes) > 0


def test_generate_pdf_with_different_shifts():
    """Test PDF generation for all shift types"""
    shifts = ["morning", "afternoon", "night"]

    for shift in shifts:
        form_data = get_valid_form_data()
        form_data["shift"] = shift
        form = HandoverForm(**form_data)

        pdf_bytes = generate_pdf(form)

        assert pdf_bytes is not None
        assert len(pdf_bytes) > 0


def test_generate_pdf_with_different_statuses():
    """Test PDF generation with different system statuses"""
    form_data = get_valid_form_data()

    # Test VMS statuses
    for status in [SystemStatus.NORMAL, SystemStatus.ISSUE, SystemStatus.SHUTDOWN]:
        form_data["vms_status"] = status
        form = HandoverForm(**form_data)
        pdf_bytes = generate_pdf(form)
        assert pdf_bytes is not None

    # Test network statuses
    for status in [NetworkStatus.STABLE, NetworkStatus.UNSTABLE, NetworkStatus.SHUTDOWN]:
        form_data["network_status"] = status
        form = HandoverForm(**form_data)
        pdf_bytes = generate_pdf(form)
        assert pdf_bytes is not None


def test_form_validation_invalid_shift():
    """Test that invalid shift raises validation error"""
    form_data = get_valid_form_data()
    form_data["shift"] = "invalid_shift"

    with pytest.raises(ValueError):
        HandoverForm(**form_data)


def test_form_validation_invalid_signature():
    """Test that invalid signature format raises validation error"""
    form_data = get_valid_form_data()
    form_data["outgoing_signature"] = "invalid_signature"

    with pytest.raises(ValueError):
        HandoverForm(**form_data)


def test_form_validation_missing_required_fields():
    """Test that missing required fields raise validation error"""
    with pytest.raises(ValueError):
        HandoverForm(
            handover_datetime="2024-01-15T14:00:00",
            shift="morning"
            # Missing other required fields
        )


def test_generate_pdf_with_minimal_data():
    """Test PDF generation with only required fields"""
    minimal_data = {
        "handover_datetime": "2024-01-15T14:00:00",
        "shift": "morning",
        "outgoing_operator": "John",
        "incoming_operator": "Jane",
        "vms_status": SystemStatus.NORMAL,
        "network_status": NetworkStatus.STABLE,
        "outgoing_signature": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "incoming_signature": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
    }

    form = HandoverForm(**minimal_data)
    pdf_bytes = generate_pdf(form)

    assert pdf_bytes is not None
    assert isinstance(pdf_bytes, bytes)
    assert len(pdf_bytes) > 0
