def get_funding_prompt(
    business_name,
    location,
    budget
):
    return f"""
You are a startup funding expert.

Business: {business_name}
Location: {location}
Required Budget: ₹{budget}

Provide:

1. Eligible Government Schemes
2. Bank Loan Options
3. Mudra Loan Eligibility
4. PMEGP Eligibility
5. Startup India Benefits
6. Expected Loan Amount
7. Documents Required
8. Application Process

Return in structured format.
"""