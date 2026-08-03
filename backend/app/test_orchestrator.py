from agents.orchestrator_agent import orchestrator_agent

report = orchestrator_agent.generate_business_report(
    business_name="Tea Shop",
    location="Chennai",
    budget=500000
)

print(report)