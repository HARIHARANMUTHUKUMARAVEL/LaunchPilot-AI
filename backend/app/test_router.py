# test_router.py

from services.llm_router import llm_router

response = llm_router.generate(
    "Give me 3 business ideas under 5 lakh"
)

print(response)