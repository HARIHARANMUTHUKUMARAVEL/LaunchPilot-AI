from services.llm_router import llm_router
import json


class BusinessHealthAgent:

    def analyze(self, health):

        prompt = f"""
You are an expert business consultant.

Business Health:

{json.dumps(health, indent=2)}

Return ONLY valid JSON.

{{
    "summary":"",
    "recommendations":[
        "",
        "",
        ""
    ]
}}
"""

        response = llm_router.generate(prompt)

        try:
            start = response.find("{")
            end = response.rfind("}") + 1
            return json.loads(response[start:end])

        except Exception:

            return {

                "summary": "Unable to generate recommendation.",

                "recommendations": []

            }


business_health_agent = BusinessHealthAgent()