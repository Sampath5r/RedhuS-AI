"""
Decision Service
RedhuS AI v2.0

Central Decision Authority
-------------------------------------------------

Purpose:
Combine:

- LLM analysis
- Priority specialist
- Team specialist
- Category
- Duplicate intelligence
- Similar incident intelligence

into ONE consistent final decision.

IMPORTANT:

This service does NOT call the LLM.
This service does NOT retrieve RAG.

It only reconciles already-generated intelligence.
"""


# =========================================================
# CONSTANTS
# =========================================================

ALLOWED_PRIORITIES = {
    "LOW",
    "MEDIUM",
    "HIGH",
    "CRITICAL"
}


# =========================================================
# NORMALIZE PRIORITY
# =========================================================

def _normalize_priority(
        priority
):

    if not priority:

        return "MEDIUM"

    priority = str(
        priority
    ).strip().upper()

    if priority not in ALLOWED_PRIORITIES:

        return "MEDIUM"

    return priority


# =========================================================
# NORMALIZE TEAM
# =========================================================

def _normalize_team(
        team
):

    if not team:

        return "IT Support"

    return str(
        team
    ).strip()


# =========================================================
# NORMALIZE CONFIDENCE
# =========================================================

def _normalize_confidence(
        confidence
):

    try:

        confidence = float(
            confidence
        )

    except (
        ValueError,
        TypeError
    ):

        confidence = 0.50

    if confidence > 1:

        confidence /= 100

    return max(
        0.0,
        min(
            confidence,
            1.0
        )
    )


# =========================================================
# FINAL DECISION
# =========================================================

def make_final_decision(
        ai_result,
        priority_signal=None,
        team_signal=None,
        duplicate_result=None,
        similar_result=None
):
    """
    Build one final consistent decision.
    """

    ai_result = (
        ai_result
        if isinstance(ai_result, dict)
        else {}
    )

    # =====================================================
    # AI BASE
    # =====================================================

    issue = (
        ai_result.get(
            "issue"
        )
        or
        "Unknown issue"
    )

    category = (
        ai_result.get(
            "category"
        )
        or
        "General"
    )

    ai_priority = _normalize_priority(
        ai_result.get(
            "priority"
        )
    )

    ai_team = _normalize_team(
        ai_result.get(
            "assigned_team"
        )
    )

    resolution = (
        ai_result.get(
            "resolution"
        )
        or
        "Follow the recommended troubleshooting steps."
    )

    steps = ai_result.get(
        "troubleshooting_steps",
        []
    )

    if not isinstance(
        steps,
        list
    ):

        steps = []

    confidence = _normalize_confidence(
        ai_result.get(
            "confidence",
            0.50
        )
    )

    reasoning = ai_result.get(
        "reasoning",
        {}
    )

    if not isinstance(
        reasoning,
        dict
    ):

        reasoning = {}

    # =====================================================
    # SPECIALIST PRIORITY
    # =====================================================

    specialist_priority = _normalize_priority(
        priority_signal
    )

    # =====================================================
    # PRIORITY RECONCILIATION
    # =====================================================

    final_priority = ai_priority

    priority_reason = (
        reasoning.get(
            "priority_reasoning"
        )
        or
        ""
    )

    if priority_signal:

        # If LLM and specialist agree,
        # confidence increases.

        if ai_priority == specialist_priority:

            final_priority = ai_priority

            priority_reason = (
                f"{final_priority} priority is supported "
                f"by both the AI analysis and the priority "
                f"intelligence signal based on the reported "
                f"impact and urgency."
            )

            confidence = min(
                confidence + 0.03,
                1.0
            )

        else:

            # The specialist signal is used as
            # supporting evidence only.
            #
            # LLM remains the semantic decision maker,
            # but we explicitly record the reconciliation.

            final_priority = ai_priority

            priority_reason = (
                f"The AI selected {ai_priority} priority "
                f"after evaluating the reported impact. "
                f"The specialist priority signal suggested "
                f"{specialist_priority}; the final decision "
                f"follows the incident context used by the "
                f"central decision engine."
            )

    # =====================================================
    # TEAM RECONCILIATION
    # =====================================================

    specialist_team = _normalize_team(
        team_signal
    )

    final_team = ai_team

    team_reason = (
        reasoning.get(
            "team_reasoning"
        )
        or
        ""
    )

    if team_signal:

        if (
            ai_team.lower()
            ==
            specialist_team.lower()
        ):

            final_team = ai_team

            team_reason = (
                f"{final_team} is supported by both "
                f"the AI analysis and the specialist "
                f"team recommendation."
            )

            confidence = min(
                confidence + 0.03,
                1.0
            )

        else:

            final_team = ai_team

            team_reason = (
                f"The AI selected {ai_team} after "
                f"evaluating the issue and available "
                f"technical context. The specialist "
                f"recommendation was {specialist_team}; "
                f"the final team follows the central "
                f"incident analysis."
            )

    # =====================================================
    # DUPLICATE
    # =====================================================

    duplicate_ticket_id = None

    if isinstance(
        duplicate_result,
        dict
    ):

        if duplicate_result.get(
            "is_duplicate",
            False
        ):

            duplicate_ticket_id = (
                duplicate_result.get(
                    "matched_ticket_id"
                )
            )

            if not duplicate_ticket_id:

                similar_ticket = (
                    duplicate_result.get(
                        "similar_ticket"
                    )
                )

                if isinstance(
                    similar_ticket,
                    dict
                ):

                    duplicate_ticket_id = (
                        similar_ticket.get(
                            "ticket_id"
                        )
                    )

    # =====================================================
    # SIMILAR INCIDENT
    # =====================================================

    if similar_result is None:

        similar_result = []

    if not isinstance(
        similar_result,
        list
    ):

        similar_result = []

    # =====================================================
    # FINAL REASONING
    # =====================================================

    final_reasoning = {

        "issue_understanding": (
            reasoning.get(
                "issue_understanding"
            )
            or
            f"AI identified the reported issue as: {issue}"
        ),

        "category_reasoning": (
            reasoning.get(
                "category_reasoning"
            )
            or
            f"The issue was classified as {category} "
            f"based on the reported symptoms."
        ),

        "priority_reasoning": (
            priority_reason
            or
            f"{final_priority} priority was selected "
            f"based on the reported business impact."
        ),

        "team_reasoning": (
            team_reason
            or
            f"{final_team} was selected based on "
            f"the issue category and technical requirements."
        ),

        "resolution_reasoning": (
            reasoning.get(
                "resolution_reasoning"
            )
            or
            resolution
        )

    }

    # =====================================================
    # FINAL RESULT
    # =====================================================

    return {

        "issue":
            issue,

        "category":
            category,

        "priority":
            final_priority,

        "assigned_team":
            final_team,

        "troubleshooting_steps":
            steps,

        "resolution":
            resolution,

        "confidence":
            confidence,

        "reasoning":
            final_reasoning,

        "duplicate_ticket_id":
            duplicate_ticket_id,

        "similar_incidents":
            similar_result

    }