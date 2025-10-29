from pydantic import BaseModel, Field, validator
from typing import List, Optional
from enum import Enum


class SystemStatus(str, Enum):
    NORMAL = "Normal"
    ISSUE = "Issue"
    SHUTDOWN = "Shutdown"


class NetworkStatus(str, Enum):
    STABLE = "Stable"
    UNSTABLE = "Unstable"
    SHUTDOWN = "Shutdown"


class Incident(BaseModel):
    id: str
    description: str
    priority: str
    status: str


class ClientDirective(BaseModel):
    client: str
    request_details: str
    due_by: str
    status: str


class HandoverForm(BaseModel):
    # General Info
    handover_datetime: str
    shift: str  # "morning", "afternoon", "night"
    outgoing_operator: str = Field(min_length=1)
    incoming_operator: str = Field(min_length=1)

    # Section 1: System Status
    vms_status: SystemStatus
    cameras_online: Optional[int] = Field(default=0, ge=0)
    cameras_offline: Optional[int] = Field(default=0, ge=0)
    cameras_with_issues: Optional[str] = ""
    network_status: NetworkStatus

    # Section 2: Incidents
    incidents: List[Incident] = []

    # Section 3: Client Directives
    client_directives: List[ClientDirective] = []

    # Section 4: Pending Tasks
    scheduled_tasks: Optional[str] = ""
    reports_pending: Optional[str] = ""
    other_tasks: Optional[str] = ""

    # Section 5: Additional Notes
    special_events: Optional[str] = ""
    safety_concerns: Optional[str] = ""
    outgoing_notes: Optional[str] = ""
    incoming_notes: Optional[str] = ""

    # Section 6: Signatures
    outgoing_signature: str
    incoming_signature: str

    @validator('shift')
    def validate_shift(cls, v):
        if v not in ['morning', 'afternoon', 'night']:
            raise ValueError('Invalid shift selection. Must be morning, afternoon, or night')
        return v

    @validator('outgoing_signature', 'incoming_signature')
    def validate_signature(cls, v):
        if not v or not v.startswith('data:image/png;base64,'):
            raise ValueError('Invalid signature format. Must be base64 encoded PNG image')
        return v

    class Config:
        use_enum_values = True
