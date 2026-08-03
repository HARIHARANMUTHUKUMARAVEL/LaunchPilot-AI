from services.llm_router import llm_router
from prompts.roadmap_prompt import get_roadmap_prompt


class RoadmapAgent:

    def generate_roadmap(
        self,
        business_name,
        location,
        budget
    ):

        prompt = get_roadmap_prompt(
            business_name,
            location,
            budget
        )

        return llm_router.generate(prompt)


roadmap_agent = RoadmapAgent()