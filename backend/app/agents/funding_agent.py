from services.llm_router import llm_router
from prompts.funding_prompt import get_funding_prompt


class FundingAgent:

    def get_funding_options(
        self,
        business_name,
        location,
        budget
    ):

        prompt = get_funding_prompt(
            business_name,
            location,
            budget
        )

        return llm_router.generate(prompt)


funding_agent = FundingAgent()