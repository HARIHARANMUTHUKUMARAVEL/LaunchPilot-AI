def get_license_prompt(
    business_name,
    location
):
    return f"""
You are a business compliance expert.

Business: {business_name}
Location: {location}

Provide:

1. Required Licenses
2. Why each license is needed
3. Estimated Cost
4. Application Process
5. Processing Time
6. Government Website (if applicable)

Return in a structured format.
"""