"""Environment-driven configuration for the bot."""

import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    PORT = int(os.environ.get("PORT", 3978))
    APP_ID = os.environ.get("MICROSOFT_APP_ID", "")
    APP_PASSWORD = os.environ.get("MICROSOFT_APP_PASSWORD", "")
    APP_TYPE = os.environ.get("MICROSOFT_APP_TYPE", "MultiTenant")
    APP_TENANT_ID = os.environ.get("MICROSOFT_APP_TENANT_ID", "")
