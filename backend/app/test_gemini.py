from services.gemini_service import gemini_service

response = gemini_service.generate(
    "Give me 3 business ideas under 5 lakh rupees"
)

print(response)