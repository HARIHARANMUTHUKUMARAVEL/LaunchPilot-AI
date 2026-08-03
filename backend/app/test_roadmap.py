from agents.roadmap_agent import roadmap_agent

response = roadmap_agent.generate_roadmap(
    business_name="Tea Shop",
    location="Chennai",
    budget=500000
)

print(response)