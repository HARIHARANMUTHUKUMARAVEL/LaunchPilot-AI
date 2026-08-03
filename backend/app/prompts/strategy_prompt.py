def get_strategy_prompt(
    business_name,
    location,
    budget
):
    return f"""
You are an expert business consultant.

Generate a detailed business strategy.

Business Name: {business_name}
Location: {location}
Budget: ₹{budget}

Provide:

1. Business Overview
2. Target Customers
3. Revenue Streams
4. SWOT Analysis
5. Marketing Strategy
6. Growth Opportunities

Make it practical and beginner friendly.
"""