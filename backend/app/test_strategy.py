from agents.strategy_agent import strategy_agent

response = strategy_agent.generate_strategy(
    business_name="Tea Shop",
    location="Chennai",
    budget=500000
)

print(response)