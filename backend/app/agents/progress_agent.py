from services.llm_router import llm_router
from prompts.progress_prompt import get_progress_prompt


class ProgressAgent:

    def evaluate_progress(
        self,
        business_name
    ):

        prompt = get_progress_prompt(
            business_name
        )

        return llm_router.generate(prompt)


progress_agent = ProgressAgent()