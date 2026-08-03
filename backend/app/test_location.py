from agents.location_agent import location_agent

response = location_agent.analyze_locations(
    business_name="Tea Shop",
    city="Chennai",
    budget=500000
)

print(response)