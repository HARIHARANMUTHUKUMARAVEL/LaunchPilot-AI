from agents.cost_agent import cost_agent

response = cost_agent.generate_cost_estimation(
    business_name="Tea Shop",
    location="Chennai",
    budget=500000
)

print(response)