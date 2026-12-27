"""
Utility Functions
RedhuS AI v2.0
"""

import uuid
import json
import logging

from datetime import datetime

from config import (
    LOG_LEVEL,
    LOG_FILE
)



# ---------------------------------------------------------
# Logger
# ---------------------------------------------------------

logging.basicConfig(
    filename=LOG_FILE,
    level=getattr(
        logging,
        LOG_LEVEL
    ),
    format=
    "%(asctime)s | %(levelname)s | %(message)s"
)


logger = logging.getLogger(
    "AI_SERVICE_DESK"
)



# ---------------------------------------------------------
# ID Generator
# ---------------------------------------------------------

def generate_id(prefix="ID"):

    unique_id = uuid.uuid4().hex[:8]

    return f"{prefix}-{unique_id}"



# ---------------------------------------------------------
# Timestamp
# ---------------------------------------------------------

def current_timestamp():

    return datetime.now()



def formatted_timestamp():

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )



# ---------------------------------------------------------
# Text Processing
# ---------------------------------------------------------

def clean_text(text):

    if not text:

        return ""


    return (
        text
        .strip()
        .replace("\n"," ")
        .replace("\t"," ")
    )



# ---------------------------------------------------------
# JSON Helpers
# ---------------------------------------------------------

def json_encode(data):

    return json.dumps(
        data,
        default=str
    )



def json_decode(data):

    try:

        return json.loads(data)

    except Exception:

        return {}



# ---------------------------------------------------------
# Safe Execution Wrapper
# ---------------------------------------------------------

def safe_execute(function):

    try:

        return function()


    except Exception as error:

        logger.exception(
            error
        )

        return None



# ---------------------------------------------------------
# Ticket Helpers
# ---------------------------------------------------------

def normalize_priority(priority):

    if not priority:

        return "MEDIUM"


    priority = priority.upper()


    allowed = [
        "LOW",
        "MEDIUM",
        "HIGH",
        "CRITICAL"
    ]


    if priority in allowed:

        return priority


    return "MEDIUM"



def normalize_status(status):

    if not status:

        return "OPEN"


    status = status.upper()


    allowed = [
        "OPEN",
        "IN_PROGRESS",
        "RESOLVED",
        "CLOSED"
    ]


    if status in allowed:

        return status


    return "OPEN"