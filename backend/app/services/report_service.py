from datetime import datetime
from bson import ObjectId

from database.mongodb import db
from services.milestone_service import milestone_service
from services.roadmap_service import roadmap_service


class ReportService:

    def save_report(self, report):

        report["created_at"] = datetime.utcnow()

        result = db.reports.insert_one(report)

        report_id = str(result.inserted_id)

        print("=" * 50)
        print("Report Saved")
        print("Report ID:", report_id)
        print("=" * 50)

        roadmap_service.create_roadmap(report_id)

        milestone_service.create_initial_milestones(
            report_id,
            report["user_id"]
        )

        return report_id

    def get_report(self, report_id, user_id):

        report = db.reports.find_one(
            {
                "_id": ObjectId(report_id),
                "user_id": user_id
            }
        )

        if report:
            report["_id"] = str(report["_id"])

        return report

    def get_user_reports(self, user_id):
        reports = list(db.reports.find({"user_id": user_id}).sort("created_at", -1))
        for r in reports:
            r["_id"] = str(r["_id"])
        return reports


report_service = ReportService()