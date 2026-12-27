"""
Configuration Manager
RedhuS AI v2.0

Centralized application configuration.
Loads environment variables and exposes them across services.
"""

import os
from pathlib import Path
from dotenv import load_dotenv


# ---------------------------------------------------------
# Load Environment Variables
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH)


# ---------------------------------------------------------
# Application Settings
# ---------------------------------------------------------

APP_NAME = "RedhuS AI"

APP_VERSION = "2.0.0"

ENVIRONMENT = os.getenv(
    "ENVIRONMENT",
    "development"
)


# ---------------------------------------------------------
# Database Configuration
# ---------------------------------------------------------

MYSQL_HOST = os.getenv(
    "MYSQL_HOST",
    "localhost"
)

MYSQL_PORT = int(
    os.getenv(
        "MYSQL_PORT",
        3306
    )
)

MYSQL_USER = os.getenv(
    "MYSQL_USER",
    "root"
)

MYSQL_PASSWORD = os.getenv(
    "MYSQL_PASSWORD",
    ""
)

MYSQL_DATABASE = os.getenv(
    "MYSQL_DATABASE",
    "ai_service_desk"
)


# ---------------------------------------------------------
# LLM Configuration
# ---------------------------------------------------------

LLM_PROVIDER = os.getenv(
    "LLM_PROVIDER",
    "gemini"
)


GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY",
    ""
)


OPENROUTER_API_KEY = os.getenv(
    "OPENROUTER_API_KEY",
    ""
)


LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "gemini-2.0-flash"
)
# -------------------------------------------------
# Hugging Face Configuration
# -------------------------------------------------

HF_TOKEN = os.getenv(
    "HF_TOKEN",
    ""
)

# ---------------------------------------------------------
# Embedding Configuration
# ---------------------------------------------------------

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)


# ---------------------------------------------------------
# Vector Database Configuration
# ---------------------------------------------------------

CHROMA_DB_PATH = os.getenv(
    "CHROMA_DB_PATH",
    str(BASE_DIR / "chroma_db")
)


KNOWLEDGE_BASE_PATH = os.getenv(
    "KNOWLEDGE_BASE_PATH",
    str(BASE_DIR / "docs")
)


# ---------------------------------------------------------
# AI Settings
# ---------------------------------------------------------

SIMILARITY_THRESHOLD = float(
    os.getenv(
        "SIMILARITY_THRESHOLD",
        0.80
    )
)


MAX_HISTORY_RESULTS = int(
    os.getenv(
        "MAX_HISTORY_RESULTS",
        5
    )
)


MAX_RAG_RESULTS = int(
    os.getenv(
        "MAX_RAG_RESULTS",
        4
    )
)


# ---------------------------------------------------------
# Logging
# ---------------------------------------------------------

LOG_LEVEL = os.getenv(
    "LOG_LEVEL",
    "INFO"
)


LOG_FILE = BASE_DIR / "logs" / "app.log"


# Create logs directory

LOG_FILE.parent.mkdir(
    exist_ok=True
)


# ---------------------------------------------------------
# Application Constants
# ---------------------------------------------------------

TICKET_STATUS = [
    "OPEN",
    "IN_PROGRESS",
    "RESOLVED",
    "CLOSED"
]


PRIORITY_LEVELS = [
    "LOW",
    "MEDIUM",
    "HIGH",
    "CRITICAL"
]


SUPPORT_TEAMS = [
    "Network Support",
    "Hardware Support",
    "Software Support",
    "Security Team",
    "Application Support"
]