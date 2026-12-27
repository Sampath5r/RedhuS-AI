from incident_service import process_ticket


def generate_response(user_input):

    result = process_ticket(user_input)

    response = f"""
### 🧠 AI Analysis

**Issue:** {result['issue']}

**Priority:** {result['predicted_priority']}

**Assigned Team:** {result['assigned_team']}

### 🛠 Suggested Resolution

{result['resolution']}
"""

    if result.get("recommended_resolution"):
        response += f"""

### 💡 Similar Case Resolution

{result['recommended_resolution']}
"""

    return response, result