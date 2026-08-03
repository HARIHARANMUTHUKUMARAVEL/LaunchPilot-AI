from agents.strategy_agent import strategy_agent
from agents.cost_agent import cost_agent
from agents.location_agent import location_agent
from agents.license_agent import license_agent
from agents.funding_agent import funding_agent
from agents.roadmap_agent import roadmap_agent
from agents.progress_agent import progress_agent

from services.report_service import report_service


class OrchestratorAgent:

    def generate_business_report(

        self,
        business_name,
        location,
        budget,
        user_id

    ):

        print("Running Strategy Agent...")
        strategy = strategy_agent.generate_strategy(
            business_name,
            location,
            budget
        )

        print("Running Cost Agent...")
        cost = cost_agent.generate_cost_estimation(
            business_name,
            location,
            budget
        )

        print("Running Location Agent...")
        location_analysis = location_agent.analyze_locations(
            business_name,
            location,
            budget
        )

        print("Running License Agent...")
        licenses = license_agent.get_licenses(
            business_name,
            location
        )

        print("Running Funding Agent...")
        funding = funding_agent.get_funding_options(
            business_name,
            location,
            budget
        )

        print("Running Roadmap Agent...")
        roadmap = roadmap_agent.generate_roadmap(
            business_name,
            location,
            budget
        )

        print("Running Progress Agent...")
        progress = progress_agent.evaluate_progress(
            business_name
        )

        final_report = {

            "user_id": user_id,

            "business_name": business_name,
            "location": location,
            "budget": budget,

            "strategy": strategy,
            "cost": cost,
            "location_analysis": location_analysis,
            "licenses": licenses,
            "funding": funding,
            "roadmap": roadmap,
            "progress": progress

        }

        report_id = report_service.save_report(
            final_report
        )

        return {

            "report_id": report_id,
            "message": "Business report generated successfully"

        }
    def ask_agents(
    self,
    business_name,
    location,
    budget,
    user_query
    ):

        strategy = strategy_agent.generate_strategy(
        business_name,
        location,
        budget
        )

        cost = cost_agent.generate_cost_estimation(
        business_name,
        location,
        budget
        )

        location_result = location_agent.analyze_locations(
        business_name,
        location,
        budget
        )

        licenses = license_agent.get_licenses(
        business_name,
        location
        )

        funding = funding_agent.get_funding_options(
        business_name,
        location,
        budget
        )

        roadmap = roadmap_agent.generate_roadmap(
        business_name,
        location,
        budget
        )

        progress = progress_agent.evaluate_progress(
        business_name
        )

        return {

        "question": user_query,

        "strategy": strategy,

        "cost": cost,

        "location": location_result,

        "licenses": licenses,

        "funding": funding,

        "roadmap": roadmap,

        "progress": progress

    }


orchestrator_agent = OrchestratorAgent()