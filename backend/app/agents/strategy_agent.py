from services.llm_router import llm_router
from prompts.strategy_prompt import get_strategy_prompt


class StrategyAgent:

    def generate_strategy(
        self,
        business_name,
        location,
        budget
    ):

        prompt = get_strategy_prompt(
            business_name,
            location,
            budget
        )

        response = llm_router.generate(prompt)

        return response


strategy_agent = StrategyAgent()