from agents.license_agent import license_agent

response = license_agent.get_licenses(
    business_name="Tea Shop",
    location="Chennai"
)

print(response)