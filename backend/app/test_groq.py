# test_groq.py

from services.groq_service import groq_service

response = groq_service.generate(
    "Give me 3 startup ideas under 5 lakh"
)

print(response)