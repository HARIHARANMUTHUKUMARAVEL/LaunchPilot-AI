from services.groq_service import groq_service
from services.openrouter_service import openrouter_service
from services.gemini_service import gemini_service


class LLMRouter:

    def generate(self, prompt):

        # =========================
        # Try Groq First
        # =========================
        try:

            print("Using Groq...")

            response = groq_service.generate(prompt)

            if response:

                if response.startswith("Error:"):
                    raise Exception(response)

                return response

        except Exception as e:

            print(f"Groq Failed: {e}")

        # =========================
        # Try OpenRouter
        # =========================
        try:

            print("Using OpenRouter...")

            response = openrouter_service.generate(prompt)

            if response:

                if response.startswith("Error:"):
                    raise Exception(response)

                return response

        except Exception as e:

            print(f"OpenRouter Failed: {e}")

        # =========================
        # Try Gemini
        # =========================
        try:

            print("Using Gemini...")

            response = gemini_service.generate(prompt)

            if response:

                if response.startswith("Error:"):
                    raise Exception(response)

                return response

        except Exception as e:

            print(f"Gemini Failed: {e}")

        return """
{
    "reply":"Sorry, all AI providers are currently unavailable.",
    "actions":[],
    "memory":{
        "business_name":null,
        "budget":null,
        "location":null,
        "goal":null,
        "preference":null,
        "note":null
    }
}
"""


llm_router = LLMRouter()