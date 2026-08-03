from services.llm_router import llm_router
from prompts.cost_prompt import get_cost_prompt


class CostAgent:

    def generate_cost_estimation(
        self,
        business_name,
        location,
        budget
    ):

        prompt = get_cost_prompt(
            business_name,
            location,
            budget
        )

        return llm_router.generate(prompt)


cost_agent = CostAgent()