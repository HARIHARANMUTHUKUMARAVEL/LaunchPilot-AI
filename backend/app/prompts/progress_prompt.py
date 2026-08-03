def get_progress_prompt(
    business_name
):
    return f"""
You are a startup progress evaluator.

Business: {business_name}

Evaluate:

1. Business Strategy
2. Cost Planning
3. Location Selection
4. License Readiness
5. Funding Readiness
6. Marketing Readiness

For each give:

- Status (Completed / In Progress / Pending)
- Score

Finally provide:

Overall Business Readiness Score (0-100)

And next recommended actions.
"""