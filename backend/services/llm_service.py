"""
LLM Service
RedhuS AI v2.0

Premium AI Decision Engine
-------------------------------------------------

Responsibilities:
- OpenRouter LLM integration
- Internal Vector RAG
- Structured AI analysis
- Specialist intelligence awareness
- Robust JSON parsing
- AI confidence
- AI reasoning
- Safe fallback handling

Architecture:

TicketService
      |
      +--> Priority Service
      |
      +--> Team Recommendation Service
      |
      +--> Duplicate Detection
      |
      +--> Similar Incident Intelligence
      |
      +--> LLM Service
              |
              +--> Vector RAG
              |
              +--> ONE LLM CALL
      |
      +--> Decision Service
              |
              +--> FINAL DECISION


IMPORTANT:

RAG is an INTERNAL AI capability.

Raw RAG documents are NEVER:
- returned to frontend
- stored in Ticket
- stored inside ai_summary
- displayed to users
"""

import json
import re

from openai import OpenAI

from config import (
    OPENROUTER_API_KEY,
    LLM_MODEL
)

from services.rag_service import (
    build_rag_context
)


# =========================================================
# OPENROUTER CLIENT
# =========================================================

client = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key=OPENROUTER_API_KEY

)


# =========================================================
# JSON EXTRACTION
# =========================================================

def _extract_json(content):
    """
    Safely extract JSON from an LLM response.
    """

    if content is None:
        raise ValueError(
            "LLM returned an empty response."
        )

    content = str(content).strip()

    if not content:
        raise ValueError(
            "LLM returned an empty response."
        )

    # -----------------------------------------------------
    # Remove markdown fences
    # -----------------------------------------------------

    content = re.sub(
        r"```(?:json)?",
        "",
        content,
        flags=re.IGNORECASE
    )

    content = content.replace(
        "```",
        ""
    ).strip()

    # -----------------------------------------------------
    # Remove prefixes
    # -----------------------------------------------------

    content = re.sub(
        r"^\s*(JSON|Response|Answer)\s*:\s*",
        "",
        content,
        flags=re.IGNORECASE
    ).strip()

    # -----------------------------------------------------
    # Direct JSON
    # -----------------------------------------------------

    try:

        parsed = json.loads(content)

        if isinstance(parsed, dict):
            return parsed

    except json.JSONDecodeError:
        pass

    # -----------------------------------------------------
    # Embedded JSON
    # -----------------------------------------------------

    start = content.find("{")
    end = content.rfind("}")

    if (
        start != -1
        and end != -1
        and end > start
    ):

        json_text = content[
            start:end + 1
        ]

        try:

            parsed = json.loads(
                json_text
            )

            if isinstance(parsed, dict):
                return parsed

        except json.JSONDecodeError:
            pass

    raise ValueError(
        "Unable to extract valid JSON from LLM response."
    )


# =========================================================
# NORMALIZE AI RESPONSE
# =========================================================

def _normalize_ai_response(
        result,
        ticket_text
):
    """
    Converts raw LLM output into the stable
    RedhuS AI contract.
    """

    if not isinstance(result, dict):
        result = {}

    # =====================================================
    # ISSUE
    # =====================================================

    issue = result.get("issue")

    if not issue:
        issue = ticket_text

    issue = str(issue).strip()

    # =====================================================
    # CATEGORY
    # =====================================================

    category = result.get("category")

    if not category:
        category = "General"

    category = str(category).strip()

    # =====================================================
    # PRIORITY
    # =====================================================

    priority = result.get("priority")

    if not priority:
        priority = "MEDIUM"

    priority = str(
        priority
    ).strip().upper()

    allowed_priorities = {
        "LOW",
        "MEDIUM",
        "HIGH",
        "CRITICAL"
    }

    if priority not in allowed_priorities:
        priority = "MEDIUM"

    # =====================================================
    # TEAM
    # =====================================================

    assigned_team = result.get(
        "assigned_team"
    )

    if not assigned_team:
        assigned_team = "IT Support"

    assigned_team = str(
        assigned_team
    ).strip()

    # =====================================================
    # TROUBLESHOOTING
    # =====================================================

    troubleshooting_steps = result.get(
        "troubleshooting_steps",
        []
    )

    if not isinstance(
        troubleshooting_steps,
        list
    ):

        troubleshooting_steps = [
            troubleshooting_steps
        ]

    cleaned_steps = []

    for step in troubleshooting_steps:

        if step is None:
            continue

        step = str(step).strip()

        if step:
            cleaned_steps.append(step)

    # Remove duplicates while preserving order

    troubleshooting_steps = list(
        dict.fromkeys(
            cleaned_steps
        )
    )

    # =====================================================
    # RESOLUTION
    # =====================================================

    resolution = result.get(
        "resolution"
    )

    if not resolution:

        resolution = (
            "Follow the recommended troubleshooting "
            "steps and contact the assigned support "
            "team if the issue persists."
        )

    resolution = str(
        resolution
    ).strip()

    # =====================================================
    # CONFIDENCE
    # =====================================================

    confidence = result.get(
        "confidence",
        0.90
    )

    try:

        confidence = float(
            confidence
        )

    except (
        ValueError,
        TypeError
    ):

        confidence = 0.90

    if confidence > 1:
        confidence /= 100

    confidence = max(
        0.0,
        min(
            confidence,
            1.0
        )
    )

    # =====================================================
    # REASONING
    # =====================================================

    reasoning = result.get(
        "reasoning",
        {}
    )

    if not isinstance(
        reasoning,
        dict
    ):

        reasoning = {}

    issue_reasoning = (
        reasoning.get(
            "issue_understanding"
        )
        or
        f"AI detected this issue as: {issue}"
    )

    category_reasoning = (
        reasoning.get(
            "category_reasoning"
        )
        or
        f"The issue was classified under "
        f"{category} based on the reported symptoms."
    )

    priority_reasoning = (
        reasoning.get(
            "priority_reasoning"
        )
        or
        f"{priority} priority was selected based "
        f"on the reported business impact and urgency."
    )

    team_reasoning = (
        reasoning.get(
            "team_reasoning"
        )
        or
        f"{assigned_team} was recommended based "
        f"on the detected issue and support requirements."
    )

    resolution_reasoning = (
        reasoning.get(
            "resolution_reasoning"
        )
        or
        resolution
    )

    # =====================================================
    # FINAL CONTRACT
    # =====================================================

    return {

        "issue":
            issue,

        "category":
            category,

        "priority":
            priority,

        "assigned_team":
            assigned_team,

        "troubleshooting_steps":
            troubleshooting_steps,

        "resolution":
            resolution,

        "confidence":
            confidence,

        "reasoning": {

            "issue_understanding":
                str(issue_reasoning).strip(),

            "category_reasoning":
                str(category_reasoning).strip(),

            "priority_reasoning":
                str(priority_reasoning).strip(),

            "team_reasoning":
                str(team_reasoning).strip(),

            "resolution_reasoning":
                str(resolution_reasoning).strip()

        }

    }


# =========================================================
# FALLBACK RESPONSE
# =========================================================

def _fallback_response(
        ticket_text,
        specialist_signals=None
):
    """
    Safe fallback when LLM is unavailable.
    """

    specialist_signals = (
        specialist_signals
        if isinstance(
            specialist_signals,
            dict
        )
        else {}
    )

    priority = str(
        specialist_signals.get(
            "priority",
            "MEDIUM"
        )
    ).upper()

    team = (
        specialist_signals.get(
            "assigned_team"
        )
        or
        "IT Support"
    )

    category = (
        specialist_signals.get(
            "category"
        )
        or
        "General"
    )

    return {

        "issue":
            ticket_text,

        "category":
            category,

        "priority":
            priority,

        "assigned_team":
            team,

        "troubleshooting_steps": [

            "Verify the reported issue.",

            "Restart the affected application "
            "or device.",

            "Check relevant connectivity "
            "and configuration settings.",

            "Contact the assigned support team "
            "if the issue continues."

        ],

        "resolution": (

            "Follow the recommended troubleshooting "
            "steps and contact the assigned support "
            "team if the issue persists."

        ),

        "confidence":
            0.50,

        "reasoning": {

            "issue_understanding":
                f"AI analyzed the reported issue: "
                f"{ticket_text}",

            "category_reasoning":
                "The category was selected using "
                "available ticket intelligence.",

            "priority_reasoning":
                f"{priority} priority was selected "
                f"using available specialist signals.",

            "team_reasoning":
                f"{team} was selected using available "
                f"team recommendation intelligence.",

            "resolution_reasoning":
                "A safe fallback resolution was "
                "provided because the primary AI "
                "analysis could not be completed."

        }

    }


# =========================================================
# SPECIALIST SIGNAL FORMATTER
# =========================================================

def _format_specialist_signals(
        specialist_signals
):
    """
    Converts specialist intelligence into a compact
    private prompt section.

    These are signals, NOT final decisions.
    """

    if not isinstance(
        specialist_signals,
        dict
    ):

        return (
            "No specialist intelligence "
            "was available."
        )

    priority = (
        specialist_signals.get(
            "priority"
        )
        or
        "UNKNOWN"
    )

    team = (
        specialist_signals.get(
            "assigned_team"
        )
        or
        "UNKNOWN"
    )

    category = (
        specialist_signals.get(
            "category"
        )
        or
        "UNKNOWN"
    )

    duplicate = (
        specialist_signals.get(
            "duplicate"
        )
        or
        {}
    )

    similar = (
        specialist_signals.get(
            "similar"
        )
        or
        []
    )

    duplicate_text = "No duplicate detected."

    if isinstance(
        duplicate,
        dict
    ):

        if duplicate.get(
            "is_duplicate",
            False
        ):

            duplicate_id = (
                duplicate.get(
                    "matched_ticket_id"
                )
                or
                duplicate.get(
                    "similar_ticket_id"
                )
                or
                "existing ticket"
            )

            duplicate_text = (
                f"Potential duplicate: {duplicate_id}"
            )

    similar_count = (
        len(similar)
        if isinstance(similar, list)
        else 0
    )

    return f"""
Specialist Priority Signal:
{priority}

Specialist Team Signal:
{team}

Specialist Category Signal:
{category}

Duplicate Intelligence:
{duplicate_text}

Similar Incident Count:
{similar_count}
""".strip()


# =========================================================
# GENERATE AI RESPONSE
# =========================================================

def generate_response(
        ticket_text,
        history="",
        specialist_signals=None
):
    """
    Generate ONE complete AI analysis.

    RAG is retrieved exactly once.

    Specialist services provide signals.
    The LLM evaluates those signals together
    with the ticket and internal knowledge.
    """

    if specialist_signals is None:
        specialist_signals = {}

    # =====================================================
    # RAG
    # =====================================================

    try:

        context = build_rag_context(
            ticket_text
        )

    except Exception as rag_error:

        print(
            "RAG retrieval warning:",
            rag_error
        )

        context = (
            "No relevant internal knowledge "
            "context was available."
        )

    # =====================================================
    # SPECIALIST SIGNALS
    # =====================================================

    specialist_context = (
        _format_specialist_signals(
            specialist_signals
        )
    )

    # =====================================================
    # PROMPT
    # =====================================================

    prompt = f"""
You are the central AI decision engine of
an enterprise IT Service Desk.

Your job is to produce ONE coherent incident
decision.

You have access to:

1. User ticket
2. Internal knowledge intelligence
3. Previous incident history
4. Specialist intelligence signals

All intelligence sources must agree as much
as reasonably possible.

IMPORTANT DECISION RULES:

- Treat specialist signals as evidence.
- Do not blindly override specialist signals.
- Do not invent a different team without evidence.
- Do not invent a different priority without evidence.
- If specialist signals are reasonable, align with them.
- If a specialist signal conflicts with the ticket,
  resolve the conflict using the actual issue impact.
- The final reasoning MUST explain the selected priority.
- The final reasoning MUST explain the selected team.
- Priority, team, category and resolution must describe
  the SAME incident.
- Never produce contradictory reasoning.

INTERNAL KNOWLEDGE IS PRIVATE.

NEVER:
- mention RAG
- mention Vector RAG
- mention document IDs
- mention similarity scores
- mention retrieval
- expose internal documents
- expose internal metadata

USER ISSUE:

{ticket_text}


SPECIALIST INTELLIGENCE:

{specialist_context}


INTERNAL KNOWLEDGE CONTEXT:

{context}


PREVIOUS INCIDENT HISTORY:

{history}


Determine:

1. Exact issue
2. Category
3. Priority
4. Responsible support team
5. Troubleshooting steps
6. Final resolution
7. Confidence
8. Reasoning

Return ONLY valid JSON.

Use EXACTLY:

{{
    "issue": "",
    "category": "",
    "priority": "",
    "assigned_team": "",
    "troubleshooting_steps": [],
    "resolution": "",
    "confidence": 0.90,
    "reasoning": {{
        "issue_understanding": "",
        "category_reasoning": "",
        "priority_reasoning": "",
        "team_reasoning": "",
        "resolution_reasoning": ""
    }}
}}
"""

    # =====================================================
    # LLM CALL
    # =====================================================

    try:

        response = client.chat.completions.create(

            model=LLM_MODEL,

            messages=[

                {
                    "role": "system",
                    "content": (
                        "You are the central enterprise "
                        "AI Service Desk decision engine. "
                        "Return ONLY valid JSON when "
                        "structured output is requested."
                    )
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.1

        )

    except Exception as llm_error:

        print(
            "\n========== LLM ERROR =========="
        )

        print(llm_error)

        print(
            "================================\n"
        )

        return _fallback_response(
            ticket_text,
            specialist_signals
        )

    # =====================================================
    # READ RESPONSE
    # =====================================================

    try:

        content = (
            response
            .choices[0]
            .message
            .content
        )

    except Exception as response_error:

        print(
            "Unable to read LLM response:",
            response_error
        )

        return _fallback_response(
            ticket_text,
            specialist_signals
        )

    print(
        "\n========== OPENROUTER RESPONSE =========="
    )

    print(content)

    print(
        "==========================================\n"
    )

    # =====================================================
    # PARSE
    # =====================================================

    try:

        result = _extract_json(
            content
        )

        return _normalize_ai_response(
            result,
            ticket_text
        )

    except Exception as parse_error:

        print(
            "\n========== LLM JSON ERROR =========="
        )

        print(parse_error)

        print(
            "====================================\n"
        )

        return _fallback_response(
            ticket_text,
            specialist_signals
        )


# =========================================================
# PUBLIC API
# =========================================================

def analyze_ticket(
        ticket,
        history="",
        specialist_signals=None
):
    """
    Public interface used by TicketService.
    """

    return generate_response(

        ticket_text=ticket,

        history=history,

        specialist_signals=specialist_signals

    )