from services.llm_router import llm_router
from prompts.license_prompt import get_license_prompt


class LicenseAgent:

    def get_licenses(
        self,
        business_name,
        location
    ):

        prompt = get_license_prompt(
            business_name,
            location
        )

        return llm_router.generate(prompt)


license_agent = LicenseAgent()