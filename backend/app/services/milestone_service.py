from database.mongodb import db
from datetime import datetime
from bson import ObjectId
from services.roadmap_agent import roadmap_agent


class MilestoneService:

    def __init__(self):
        self.milestones = db.milestones

    def create_initial_milestones(self, report_id, user_id):

        from services.report_service import report_service

        report = report_service.get_report(report_id,user_id)

        ai_milestones = roadmap_agent.generate_level(
            report=report,
            level=1
        )

        milestones = []

        for order, item in enumerate(ai_milestones, start=1):

            milestones.append({

                "user_id": user_id,
                "report_id": report_id,
                "level": 1,

                "title": item["title"],
                "description": item["description"],
                "priority": item["priority"],

                "order": order,

                "status": "pending",

                "created_by": "AI",

                "created_at": datetime.utcnow(),

                "completed_at": None

            })

        if milestones:
            db.milestones.insert_many(milestones)

    def get_milestones(self, report_id):

        milestones = list(

            db.milestones.find(

                {
                    "report_id": report_id
                }

            ).sort(

                [
                    ("level", 1),
                    ("order", 1)
                ]

            )

        )

        for milestone in milestones:

            milestone["_id"] = str(
                milestone["_id"]
            )

        return milestones

    def complete_milestone(self, milestone_id, user_id):

        from services.roadmap_service import roadmap_service

        milestone = db.milestones.find_one({

            "_id": ObjectId(milestone_id),
            "user_id": user_id

        })

        if not milestone:
            return False

        db.milestones.update_one(

    {

        "_id": ObjectId(milestone_id),
        "user_id": user_id

    },

    {

        "$set": {

            "status": "completed",
            "completed_at": datetime.utcnow()

        }

    }

        )

        report_id = milestone["report_id"]
        level = milestone["level"]

        if self.all_completed(report_id, level):
 
            print(f"Level {level} completed.")

        return True

    def all_completed(
        self,
        report_id,
        level
    ):

        pending = db.milestones.count_documents({

            "report_id": report_id,
            "level": level,
            "status": "pending"

        })

        return pending == 0

    def create_next_level(
        self,
        report_id,
        level,
        user_id
    ):

        from services.report_service import report_service

        report = report_service.get_report(
            report_id,user_id
        )

        ai_milestones = roadmap_agent.generate_level(

            report=report,
            level=level

        )

        milestones = []

        for order, item in enumerate(ai_milestones, start=1):

            milestones.append({

                "user_id": user_id,

                "report_id": report_id,

                "level": level,

                "title": item["title"],

                "description": item["description"],

                "priority": item["priority"],

                "order": order,

                "status": "pending",

                "created_by": "AI",

                "created_at": datetime.utcnow(),

                "completed_at": None

            })

        if milestones:

            db.milestones.insert_many(
                milestones
            )

    def add_milestone(
        self,
        report_id,
        level,
        title,
        description,
        priority,
        user_id
    ):

        existing = self.milestones.find_one({

            "report_id": report_id,
            "title": title

        })

        if existing:

            print(f"Milestone '{title}' already exists.")

            return False

        self.milestones.insert_one({

            "user_id": user_id,
            "report_id": report_id,
            "level": level,
            "title": title,
            "description": description,
            "priority": priority,
            "order": self.milestones.count_documents({

                "report_id": report_id,
                "level": level

            }) + 1,
            "status": "pending",
            "created_by": "AI",
            "created_at": datetime.utcnow(),
            "completed_at": None

        })

        return True

    def complete_by_title(
        self,
        report_id,
        title,
        user_id
    ):

        self.milestones.update_one(

            {
                "user_id": user_id,
                "report_id": report_id,
                "title": title
            },

            {
                "$set": {
                    "status": "completed",
                    "completed_at": datetime.utcnow()
                }
            }

        )

    def remove_by_title(
        self,
        report_id,
        title,
        user_id
    ):

        self.milestones.delete_one({

            "user_id": user_id,
            "report_id": report_id,
            "title": title

        })

    def update_priority(
        self,
        report_id,
        title,
        priority,
        user_id
    ):

        self.milestones.update_one(

            {
                "report_id": report_id,
                "title": title,
                "user_id": user_id
            },

            {
                "$set": {
                    "priority": priority
                }
            }

        )

    def reorder(
        self,
        report_id,
        title,
        order,
        user_id
    ):

        self.milestones.update_one(

            {   
                "user_id": user_id,
                "report_id": report_id,
                "title": title
            },

            {
                "$set": {
                    "order": order
                }
            }

        )


milestone_service = MilestoneService()