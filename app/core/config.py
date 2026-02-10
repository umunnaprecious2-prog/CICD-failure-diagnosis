import os
from pathlib import Path

from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

OPENAI_API_KEY: str = os.environ.get("OPENAI_API_KEY", "") or os.environ.get(
    "OPENAI_API_KEY1", ""
)
OPENAI_MODEL: str = "gpt-4o-mini"
APP_TITLE: str = "CI/CD Failure Diagnosis System"
APP_VERSION: str = "1.0.0"
