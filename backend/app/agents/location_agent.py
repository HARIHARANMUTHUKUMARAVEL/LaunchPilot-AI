from services.llm_router import llm_router
from prompts.location_prompt import get_location_prompt


class LocationAgent:

    def analyze_locations(
        self,
        business_name,
        city,
        budget
    ):

        prompt = get_location_prompt(
            business_name,
            city,
            budget
        )

        return llm_router.generate(prompt)


location_agent = LocationAgent()