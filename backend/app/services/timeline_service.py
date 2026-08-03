from datetime import datetime
from database.mongodb import db


class TimelineService:

    def add_event(
        self,
        report_id,
        event_type,
        title,
        description=""
    ):

        event = {

            "report_id": report_id,

            "event_type": event_type,

            "title": title,

            "description": description,

            "created_at": datetime.utcnow()

        }

        print("Timeline Event:", event)


        db.timeline.insert_one(event)

        return event

    def get_timeline(self, report_id):

        timeline = list(

            db.timeline.find(

                {
                    "report_id": report_id
                },

                {
                    "_id": 0
                }

            ).sort(

                "created_at",
                -1

            )

        )

        return timeline


timeline_service = TimelineService()