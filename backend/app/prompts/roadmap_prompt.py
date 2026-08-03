def get_roadmap_prompt(
    business_name,
    location,
    budget
):
    return f"""
You are a startup execution coach.

Business: {business_name}
Location: {location}
Budget: ₹{budget}

Create a detailed 90-day roadmap.

Include:

Week 1
Week 2
Week 3
Week 4

Month 2

Month 3

For each step include:
- Task
- Priority
- Expected Outcome

Make it beginner friendly.
"""