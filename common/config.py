"""
common/config.py
Central place for all environment-driven configuration.
Every other module should import `settings` from here instead of
calling os.getenv() directly - keeps provider-swapping a one-line change
(per Section 7.2 of the build plan).
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    # --- General ---
    ENV: str = os.getenv("ENV", "development")
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))

    # --- Provider selection (Section 7.2 - swap without code changes) ---
    STT_PROVIDER: str = os.getenv("STT_PROVIDER", "openai_whisper")  # or faster_whisper
    TTS_PROVIDER: str = os.getenv("TTS_PROVIDER", "openai_tts")      # or f5_tts
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "gpt5_mini")

    # --- OpenAI ---
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

    # --- VoiceLink ---
    VOICELINK_API_KEY: str = os.getenv("VOICELINK_API_KEY", "")
    VOICELINK_BASE_URL: str = os.getenv("VOICELINK_BASE_URL", "https://app.voicelink.co.in")
    VOICELINK_WEBHOOK_SECRET: str = os.getenv("VOICELINK_WEBHOOK_SECRET", "")

    # --- CRM (PGVerse Laravel) webhook target ---
    CRM_BASE_URL: str = os.getenv("CRM_BASE_URL", "https://crm.pgverse.in")
    CRM_WEBHOOK_PATH: str = os.getenv("CRM_WEBHOOK_PATH", "/api/ai/call-completed")
    CRM_API_TOKEN: str = os.getenv("CRM_API_TOKEN", "")

    # --- Call behavior defaults ---
    MAX_CALL_DURATION_SECONDS: int = int(os.getenv("MAX_CALL_DURATION_SECONDS", "180"))


settings = Settings()
