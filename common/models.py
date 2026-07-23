"""
common/models.py
Pydantic request/response models shared across the Gateway's API endpoints.
Keeping these in one place means the CRM side always has one contract to code against.
"""
from typing import Optional, List
from pydantic import BaseModel


class CampaignStartRequest(BaseModel):
    campaign_id: int
    voice_agent_id: int
    max_concurrent_calls: int = 2
    calling_window_start: Optional[str] = None  # "10:00"
    calling_window_end: Optional[str] = None    # "20:00"
    lead_ids: Optional[List[int]] = None  # optional explicit batch; otherwise AI Engine can pull from CRM


class CampaignStartResponse(BaseModel):
    accepted: bool
    campaign_id: int
    message: str


class CampaignStopRequest(BaseModel):
    campaign_id: int


class CampaignStopResponse(BaseModel):
    stopped: bool
    campaign_id: int
    message: str


class CallStartRequest(BaseModel):
    lead_id: int
    phone_number: str
    voice_agent_id: int
    owner_name: Optional[str] = None
    pg_name: Optional[str] = None
    city: Optional[str] = None
    language: Optional[str] = "Hindi"


class CallStartResponse(BaseModel):
    accepted: bool
    lead_id: int
    voicelink_call_id: Optional[str] = None
    message: str


class HealthResponse(BaseModel):
    status: str
    env: str
