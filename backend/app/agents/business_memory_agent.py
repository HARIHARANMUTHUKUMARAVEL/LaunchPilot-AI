import json

from services.llm_router import llm_router


class BusinessMemoryAgent:

    def extract(self, user_message):

        prompt = f"""
You are the Business Memory Agent for LaunchPilot AI.

Your job is to extract ONLY important business information from the user's message.

Extract these fields:

- business_name
- budget
- location
- goal
- preference
- note

Rules:

1. Return ONLY valid JSON.
2. If a field is not mentioned, return null.
3. Do NOT explain anything.
4. Do NOT add extra fields.

Example

User:
My budget is ₹10 lakh.

Output:

{{
    "business_name": null,
    "budget": "₹10 lakh",
    "location": null,
    "goal": null,
    "preference": null,
    "note": null
}}

User Message:

{user_message}
"""

        response = llm_router.generate(prompt)

        try:

            start = response.find("{")
            end = response.rfind("}") + 1

            return json.loads(response[start:end])

        except Exception:

            return {

                "business_name": None,
                "budget": None,
                "location": None,
                "goal": None,
                "preference": None,
                "note": None

            }


business_memory_agent = BusinessMemoryAgent()