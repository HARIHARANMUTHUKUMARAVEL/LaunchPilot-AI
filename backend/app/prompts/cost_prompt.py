def get_cost_prompt(
    business_name,
    location,
    budget
):
    return f"""
You are a startup cost estimation expert.

Business: {business_name}
Location: {location}
Budget: ₹{budget}

Provide:

1. Rent Cost
2. Equipment Cost
3. Inventory Cost
4. Staff Cost
5. Marketing Cost
6. License Cost
7. Emergency Fund

Return:
- Estimated amount for each
- Total Startup Cost
- Remaining Budget
- Financial Advice

Return in a structured format.
"""