from agents.funding_agent import funding_agent

response = funding_agent.get_funding_options(
    business_name="Tea Shop",
    location="Chennai",
    budget=500000
)

print(response)