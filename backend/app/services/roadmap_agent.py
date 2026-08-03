import json
from services.llm_router import llm_router


class RoadmapAgent:

    def generate_level(
        self,
        report,
        level
    ):

        prompt = f"""
You are LaunchPilot AI's Roadmap Agent.

Your job is to generate a business growth roadmap.

Business Report:
{json.dumps(report, indent=2, default=str)}

Current Level:
{level}

Rules:

1. Every level must be DIFFERENT.
2. Never repeat milestones from previous levels.
3. Generate milestones appropriate for the current stage.
4. Return exactly 5 milestones.
5. Return ONLY valid JSON.
6. Each milestone must contain:
   - title
   - description
   - priority (High, Medium or Low)

Roadmap Guide:

Level 1:
Business Foundation
Examples:
- Register Business
- Open Business Bank Account
- Obtain Licenses

Level 2:
Business Launch
Examples:
- Build Website
- Create Google Business Profile
- Launch Instagram
- Design Branding
- Setup Online Presence

Level 3:
First Customers
Examples:
- Run Marketing Campaign
- Collect Customer Reviews
- Launch Ads
- Customer Support

Level 4:
Growth
Examples:
- Hire Employees
- Automate Operations
- Improve Inventory
- CRM

Level 5+:
Scaling
Examples:
- Open Second Branch
- Expand to New City
- Raise Funding
- Franchise
- International Expansion

Return ONLY JSON like:

[
    {{
        "title":"...",
        "description":"...",
        "priority":"High"
    }}
]
"""

        response = llm_router.generate(prompt)

        try:
            start = response.find("[")
            end = response.rfind("]") + 1

            return json.loads(response[start:end])

        except Exception:

            if level == 1:

                return [

                    {
                        "title": "Register Business",
                        "description": "Register your business legally.",
                        "priority": "High"
                    },

                    {
                        "title": "Open Business Bank Account",
                        "description": "Create a business bank account.",
                        "priority": "High"
                    },

                    {
                        "title": "Apply Business License",
                        "description": "Obtain required licenses.",
                        "priority": "High"
                    },

                    {
                        "title": "Choose Business Location",
                        "description": "Finalize your business location.",
                        "priority": "Medium"
                    },

                    {
                        "title": "Create Brand Identity",
                        "description": "Create logo and branding.",
                        "priority": "Medium"
                    }

                ]

            elif level == 2:

                return [

                    {
                        "title": "Build Website",
                        "description": "Launch your business website.",
                        "priority": "High"
                    },

                    {
                        "title": "Create Google Business Profile",
                        "description": "Increase local visibility.",
                        "priority": "High"
                    },

                    {
                        "title": "Launch Instagram",
                        "description": "Create your Instagram business page.",
                        "priority": "Medium"
                    },

                    {
                        "title": "Setup Online Payments",
                        "description": "Enable online payment methods.",
                        "priority": "Medium"
                    },

                    {
                        "title": "Start Marketing Campaign",
                        "description": "Begin promoting your business.",
                        "priority": "High"
                    }

                ]

            elif level == 3:

                return [

                    {
                        "title": "Collect Customer Reviews",
                        "description": "Build trust with reviews.",
                        "priority": "High"
                    },

                    {
                        "title": "Launch Facebook Ads",
                        "description": "Reach new customers.",
                        "priority": "High"
                    },

                    {
                        "title": "Customer Loyalty Program",
                        "description": "Reward repeat customers.",
                        "priority": "Medium"
                    },

                    {
                        "title": "Analyze Sales",
                        "description": "Review sales performance.",
                        "priority": "Medium"
                    },

                    {
                        "title": "Improve Customer Support",
                        "description": "Enhance customer satisfaction.",
                        "priority": "Medium"
                    }

                ]

            else:

                return [

                    {
                        "title": "Expand Business",
                        "description": "Plan your next stage of growth.",
                        "priority": "High"
                    },

                    {
                        "title": "Hire Team Members",
                        "description": "Recruit skilled employees.",
                        "priority": "High"
                    },

                    {
                        "title": "Automate Operations",
                        "description": "Use software to improve efficiency.",
                        "priority": "Medium"
                    },

                    {
                        "title": "Track KPIs",
                        "description": "Monitor business performance.",
                        "priority": "Medium"
                    },

                    {
                        "title": "Prepare Expansion Strategy",
                        "description": "Plan long-term scaling.",
                        "priority": "High"
                    }

                ]


roadmap_agent = RoadmapAgent()