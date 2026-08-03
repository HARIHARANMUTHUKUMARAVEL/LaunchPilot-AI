def get_location_prompt(
    business_name,
    city,
    budget
):
    return f"""
You are a business location analyst.

Business: {business_name}
City: {city}
Budget: ₹{budget}

Suggest the TOP 5 locations.

For each location provide:

1. Area Name
2. Foot Traffic Score (10)
3. Competition Score (10)
4. Rent Affordability Score (10)
5. Growth Potential Score (10)
6. Overall Score (100)

Explain why each location is suitable.

Return as a structured report.
"""