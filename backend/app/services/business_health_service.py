from database.mongodb import db
from services.report_service import report_service
from services.roadmap_service import roadmap_service
from services.milestone_service import milestone_service
from services.business_memory_service import business_memory_service
from agents.business_health_agent import business_health_agent

class BusinessHealthService:

    def get_health(self, report_id,user_id):

        report = report_service.get_report(report_id, user_id)
        roadmap = roadmap_service.get_current_level(report_id)
        milestones = milestone_service.get_milestones(report_id)
        pending_titles = []

        for milestone in milestones:

            if milestone["status"] != "completed":
                pending_titles.append(milestone["title"])

        memory = business_memory_service.get_memory(report_id,user_id)

        score = 0

        strengths = []
        risks = []

        categories = {}

        # --------------------------
        # Report
        # --------------------------

        report_score = 20 if report else 0
        score += report_score
        categories["report"] = report_score

        if report:
            strengths.append("Business report generated")
        else:
            risks.append("Business report missing")

        # --------------------------
        # Roadmap
        # --------------------------

        roadmap_score = 20 if roadmap else 0
        score += roadmap_score
        categories["roadmap"] = roadmap_score

        if roadmap:
            strengths.append("Roadmap generated")
        else:
            risks.append("Roadmap missing")

        # --------------------------
        # Milestones
        # --------------------------

        total = len(milestones)

        completed = len(
            [m for m in milestones if m["status"] == "completed"]
        )
        pending = total - completed

        completion_percentage = 0

        if total > 0:
            completion_percentage = round((completed / total) * 100, 2)


        if total > 0:
            milestone_score = int((completed / total) * 30)
        else:
            milestone_score = 0

        score += milestone_score

        categories["milestones"] = milestone_score

        if completed > 0:
            strengths.append(f"{completed} milestones completed")

        if pending >= 5:

            risks.append({
                "severity": "High",
                "message": f"{pending} milestones are pending"

            })

        elif pending >= 3:

            risks.append({
                  "severity": "Medium",
                  "message": f"{pending} milestones are pending"
             })

        elif pending > 0:

            risks.append({
                "severity": "Low",
                "message": f"{pending} milestones are pending"
            })

        # --------------------------
        # Business Memory
        # --------------------------

        memory_score = 0

        if memory:

            if memory.get("business_name"):
                memory_score += 5

            if memory.get("budget"):
                memory_score += 5

            if memory.get("location"):
                memory_score += 5

        score += memory_score

        categories["memory"] = memory_score

        # --------------------------
        # Status
        # --------------------------

        if score >= 85:
            status = "Excellent"

        elif score >= 70:
            status = "Good"

        elif score >= 50:
            status = "Average"

        else:
            status = "Poor"

        ai = business_health_agent.analyze({
            "overall_score": score,
             "status": status,
             "progress": {
                  "completed": completed,
                   "pending": pending,
                   "completion_percentage": completion_percentage
                },
                "strengths": strengths,
                "risks": risks
        })

        return {

            "overall_score": score,

            "status": status,

            "progress": {

                "completed": completed,
                "pending": pending,
                "completion_percentage": completion_percentage

            },


            "categories": categories,

            "strengths": strengths,

            "risks": risks,

            "next_priority": pending_titles[:3],

            "summary": ai.get("summary"),

            "recommendations": ai.get("recommendations", [])
        }


business_health_service = BusinessHealthService()