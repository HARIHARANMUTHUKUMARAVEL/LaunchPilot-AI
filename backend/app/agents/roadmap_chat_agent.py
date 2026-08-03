import json

from services.llm_router import llm_router


class RoadmapChatAgent:

    def chat(
        self,
        report,
        memory,
        current_level,
        completed_milestones,
        pending_milestones,
        chat_history,
        user_message
    ):

        schema = {
            "reply": "...",
            "actions": [],
            "memory": {
                "business_name": None,
                "budget": None,
                "location": None,
                "goal": None,
                "preference": None,
                "note": None
            }
        }

        prompt = f"""
You are LaunchPilot AI.

You are an AI Business Mentor.

Your responsibilities are:

1. Reply naturally to the user.
2. Detect roadmap changes.
3. Extract important business memory.

==============================
Business Report
==============================

{json.dumps(report, indent=2, default=str)}

==============================
Business Memory
==============================

{json.dumps(memory, indent=2, default=str)}

==============================
Current Level
==============================

{current_level}

==============================
Completed Milestones
==============================

{json.dumps(completed_milestones, indent=2)}

==============================
Pending Milestones
==============================

{json.dumps(pending_milestones, indent=2)}

==============================
Recent Chat History
==============================

{json.dumps(chat_history[-5:], indent=2, default=str)}

==============================
User Message
==============================

{user_message}

==================================================

Return ONLY valid JSON.

Return JSON using EXACTLY this schema:

{json.dumps(schema, indent=2)}

==================================================

Rules

Greeting Examples

Hello
Hi
Thanks

Return:

- Friendly reply
- actions = []
- all memory fields = null

--------------------------------------------------

If the user completed a milestone

Return

actions:

[
    {{
        "type":"complete",
        "title":"..."
    }}
]

--------------------------------------------------

If the user wants to add a milestone

[
    {{
        "type":"add",
        "title":"...",
        "description":"...",
        "priority":"High"
    }}
]

--------------------------------------------------

If the user wants to remove a milestone

[
    {{
        "type":"remove",
        "title":"..."
    }}
]

--------------------------------------------------

If the user wants to update priority

[
    {{
        "type":"update_priority",
        "title":"...",
        "priority":"High"
    }}
]

--------------------------------------------------

If the user wants to reorder

[
    {{
        "type":"reorder",
        "title":"...",
        "order":1
    }}
]

--------------------------------------------------

Business Memory Extraction

Extract ONLY if mentioned.

business_name

budget

location

goal

preference

note

If not mentioned return null.

Never invent values.

Return ONLY JSON.

Do not explain anything.
"""

        response = llm_router.generate(prompt)

        try:

            start = response.find("{")
            end = response.rfind("}") + 1

            json_response = response[start:end]

            return json.loads(json_response)

        except Exception as e:

            print("\n========== ROADMAP CHAT ERROR ==========")
            print(e)
            print("----------------------------------------")
            print(response)
            print("========================================\n")

            return {
                "reply": "Sorry, I couldn't understand your request.",
                "actions": [],
                "memory": {
                    "business_name": None,
                    "budget": None,
                    "location": None,
                    "goal": None,
                    "preference": None,
                    "note": None
                }
            }


roadmap_chat_agent = RoadmapChatAgent()