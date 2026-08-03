from database.mongodb import db
from datetime import datetime


class RoadmapService:

    def create_roadmap(self, report_id):

        roadmap = {

            "report_id": report_id,
            "current_level": 1,
            "status": "active",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()

        }

        db.roadmaps.insert_one(roadmap)

    def get_roadmap(self, report_id):

        roadmap = db.roadmaps.find_one({

            "report_id": report_id

        })

        if roadmap:
            roadmap["_id"] = str(roadmap["_id"])

        return roadmap

    def get_current_level(self, report_id):

        roadmap = db.roadmaps.find_one({

            "report_id": report_id

        })

        if roadmap:
            return roadmap["current_level"]

        return 1

    def next_level(self, report_id):

        roadmap = db.roadmaps.find_one({

            "report_id": report_id

        })

        new_level = roadmap["current_level"] + 1

        db.roadmaps.update_one(

            {

                "_id": roadmap["_id"]

            },

            {

                "$set": {

                    "current_level": new_level,
                    "updated_at": datetime.utcnow()

                }

            }

        )

        return new_level

    def generate_next_level(self, report_id, user_id):

        from services.milestone_service import milestone_service

        current_level = self.get_current_level(
            report_id
        )

        next_level = current_level + 1

        db.roadmaps.update_one(

            {
                "report_id": report_id
            },

            {
                "$set": {
                    "current_level": next_level,
                    "updated_at": datetime.utcnow()
                }
            }

        )

        milestone_service.create_next_level(

            report_id,
            next_level,
            user_id

        )

        return next_level


roadmap_service = RoadmapService()