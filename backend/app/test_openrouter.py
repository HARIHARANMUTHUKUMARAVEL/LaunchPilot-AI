# test_openrouter.py

from services.openrouter_service import openrouter_service

response = openrouter_service.generate(
    "Give me 3 startup ideas under 5 lakh"
)

print(response)