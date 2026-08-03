import re
from services.business_memory_service import business_memory_service
from services.llm_router import llm_router
from services.change_service import change_service


def safe_parse_budget(budget_val):
    if not budget_val:
        return 500000
    if isinstance(budget_val, (int, float)):
        return int(budget_val)
    
    # Try parsing text like '₹10 lakh' or '10L' or '1 million'
    val_str = str(budget_val).lower().strip()
    
    # Extract numeric part
    numeric_match = re.search(r'[\d\.]+', val_str)
    if not numeric_match:
        return 500000
    
    try:
        number = float(numeric_match.group(0))
        if 'lakh' in val_str or 'l' in val_str:
            number *= 100000
        elif 'crore' in val_str or 'cr' in val_str:
            number *= 10000000
        elif 'million' in val_str or 'm' in val_str:
            number *= 1000000
        elif 'k' in val_str:
            number *= 1000
        return int(number)
    except Exception:
        return 500000


class ChatService:

    def ask_agent(
        self,
        report_id,
        agent,
        question,
        user_id
    ):

        # Load Business Memory
        memory = business_memory_service.get_memory(
            report_id,
            user_id
        )

        if not memory:

            return {
                "reply": "Business report not found.",
                "suggestions": []
            }

        # Get agent data
        agent_data = memory.get(
            agent,
            "No data available."
        )

        prompt = f"""
You are LaunchPilot AI's {agent} Agent.

==============================
BUSINESS MEMORY
==============================

Business Name:
{memory.get("business_name", "N/A")}

Location:
{memory.get("location", "N/A")}

Budget:
₹{memory.get("budget", "N/A")}

==============================
CURRENT {agent.upper()} REPORT
==============================

{agent_data}

==============================
USER QUESTION
==============================

{question}

==============================
RULES
==============================

1. Answer ONLY {agent} related questions.

2. Keep the answer short.

3. Maximum 6 bullet points.

4. Use simple English.

5. Never write large paragraphs.

6. Give practical business advice.

7. If you recommend changing:
   - Budget
   - Location
   - Strategy
   - Funding
   Mention it clearly.

8. If the question is outside your domain,
reply:

"I can answer only {agent} related questions."
"""

        answer = llm_router.generate(
            prompt
        )

        # ==========================
        # AI Suggestion Logic
        # ==========================

        suggestions = []

        question_lower = question.lower()

        # --------------------------------
        # COST AGENT
        # --------------------------------

        if agent == "cost":

            if "budget" in question_lower:

                current_budget = safe_parse_budget(
                    memory.get("budget", 500000)
                )

                suggested_budget = int(
                    current_budget * 0.8
                )

                suggestions.append({

                    "field": "budget",

                    "current_value":
                    str(current_budget),

                    "suggested_value":
                    str(suggested_budget),

                    "reason":
                    "AI recommends reducing startup investment."

                })

        # --------------------------------
        # LOCATION AGENT
        # --------------------------------

        if agent == "location":

            if (
                "location" in question_lower
                or "place" in question_lower
                or "area" in question_lower
            ):

                suggestions.append({

                    "field": "location",

                    "current_value":
                    memory.get(
                        "location",
                        "Current Location"
                    ),

                    "suggested_value":
                    "Mogappair",

                    "reason":
                    "Lower rent and growing customer demand."

                })

        # --------------------------------
        # FUNDING AGENT
        # --------------------------------

        if agent == "funding":

            if (
                "loan" in question_lower
                or "funding" in question_lower
                or "investor" in question_lower
            ):

                suggestions.append({

                    "field": "funding",

                    "current_value":
                    "Self Funding",

                    "suggested_value":
                    "Mudra Loan",

                    "reason":
                    "Government-backed startup funding."

                })

        # --------------------------------
        # STRATEGY AGENT
        # --------------------------------

        if agent == "strategy":

            if (
                "grow" in question_lower
                or "marketing" in question_lower
                or "customer" in question_lower
            ):

                suggestions.append({

                    "field": "strategy",

                    "current_value":
                    "Offline Only",

                    "suggested_value":
                    "Offline + Digital Marketing",

                    "reason":
                    "Increase customer reach and sales."

                })

        # ==========================
        # SAVE CHANGES TO MONGODB
        # ==========================

        for suggestion in suggestions:

            change_service.save_change({

                "report_id": report_id,

                "agent": agent,

                "field":
                suggestion["field"],

                "current_value":
                suggestion["current_value"],

                "suggested_value":
                suggestion["suggested_value"],

                "reason":
                suggestion["reason"]

            })

        return {

            "reply": answer,

            "suggestions": suggestions

        }


chat_service = ChatService()