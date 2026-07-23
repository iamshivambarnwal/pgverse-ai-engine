"""
gateway/main.py

The entry point for the AI Engine (Section 7 of the build plan).

Build order step 1 (Section 7.4):
    Just /health and /campaign/start returning a dummy "accepted" response,
    so the CRM's "Start Campaign" button can be wired up and tested
    end-to-end immediately, even with zero AI logic behind it.

Everything else in this file is stubbed to match the final API shape
(Section 7.3) so the CRM team can code against a stable contract from day 1,
even though most of it isn't implemented yet.
"""
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi import FastAPI
from common.config import settings
from common.logging_config import get_logger
from common.models import (
    HealthResponse,
    CampaignStartRequest,
    CampaignStartResponse,
    CampaignStopRequest,
    CampaignStopResponse,
    CallStartRequest,
    CallStartResponse,
)

logger = get_logger(__name__)

app = FastAPI(
    title="Growable AI Voice Engine",
    description="Real-time AI voice calling microservice (STT -> LLM -> TTS), built for PGVerse and reusable across products.",
    version="0.1.0",
)


@app.get("/health", response_model=HealthResponse)
def health():
    """Simple check that the service is alive - used for monitoring (Section 7.3)."""
    return HealthResponse(status="ok", env=settings.ENV)


@app.post("/campaign/start", response_model=CampaignStartResponse)
def campaign_start(payload: CampaignStartRequest):
    """
    CRM tells the AI Engine to start working through a campaign's queue.

    STEP 1 (current): dummy accepted response only - no real queue processing,
    no VoiceLink calls yet. This lets the CRM's Campaigns screen (Section 5.3)
    be built and tested against a real HTTP contract immediately.

    Later steps will:
      - pull leads from ai_queue at configured concurrency
      - respect calling_window_start / calling_window_end
      - start placing real calls via VoiceLink
    """
    logger.info(f"[DUMMY] campaign/start received for campaign_id={payload.campaign_id}")
    return CampaignStartResponse(
        accepted=True,
        campaign_id=payload.campaign_id,
        message="Campaign accepted (dummy mode - no real calls are being placed yet).",
    )


@app.post("/campaign/stop", response_model=CampaignStopResponse)
def campaign_stop(payload: CampaignStopRequest):
    """Pause/stop a running campaign (Section 7.3). Stubbed for now."""
    logger.info(f"[DUMMY] campaign/stop received for campaign_id={payload.campaign_id}")
    return CampaignStopResponse(
        stopped=True,
        campaign_id=payload.campaign_id,
        message="Campaign stop accepted (dummy mode).",
    )


@app.post("/call/start", response_model=CallStartResponse)
def call_start(payload: CallStartRequest):
    """
    Trigger a single outbound call - used for the manual "Call Now" button
    on the Lead Detail Page (Section 5.4). Stubbed for now; will eventually
    call VoiceLink's REST API to dial the number and open the /ws stream.
    """
    logger.info(f"[DUMMY] call/start received for lead_id={payload.lead_id} phone={payload.phone_number}")
    return CallStartResponse(
        accepted=True,
        lead_id=payload.lead_id,
        voicelink_call_id=None,
        message="Call accepted (dummy mode - VoiceLink integration not wired yet).",
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host=settings.HOST, port=settings.PORT, reload=True)
