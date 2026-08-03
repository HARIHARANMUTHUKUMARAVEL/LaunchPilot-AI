from datetime import datetime

from bson import ObjectId

from database.mongodb import db

from services.timeline_service import timeline_service


class BusinessMemoryService:

    def get_memory(self, report_id,user_id):

        report = db.reports.find_one(
            {
                "_id": ObjectId(report_id),
                "user_id": user_id
            }
        )

        if not report:
            return None

        memory = db.business_memory.find_one(
            {
                "report_id": report_id,
                "user_id": user_id
            },
            {
                "_id": 0
            }
        )

        if not memory:

           return {

        "business_name": report.get("business_name", ""),
        "budget": report.get("budget", ""),
        "location": report.get("location", ""),

        "preferences": [],
        "completed": [],
        "pending": [],
        "notes": [],
        "goals": []

    }

        profile = memory.get("business_profile", {})
  
        return {

    "business_name": profile.get("business_name"),

    "budget": profile.get("budget"),

    "location": profile.get("location"),

    "preferences": memory.get("preferences", []),

    "completed": memory.get("completed", []),

    "pending": memory.get("pending", []),

    "notes": memory.get("notes", []),

    "goals": memory.get("goals", [])

}


    def update_memory(
        self,
        report_id,
        user_id,
        memory
    ):

        print("Report ID:", report_id)

        memory_doc = db.business_memory.find_one(
        {
           "report_id": report_id,
           "user_id": user_id
        }
        )

        print("Existing Memory:", memory_doc)

        db.business_memory.update_one(

            {
                "report_id": report_id,
                "user_id": user_id
            },

            {
                "$setOnInsert": {

                    "user_id": user_id,
                    "report_id": report_id,
                    "business_profile": {},
                    "preferences": [],
                    "completed": [],
                    "pending": [],
                    "notes": [],
                    "goals": [],
                    "updated_at": datetime.utcnow()

                }

            },

            upsert=True

        )

        update_data = {}

        if memory.get("business_name"):

            update_data["business_profile.business_name"] = memory["business_name"]

            timeline_service.add_event(

        report_id=report_id,

        event_type="business",

        title="Business Name Updated",

        description=f"Business name set to {memory['business_name']}"
        )

        if memory.get("budget"):

            update_data["business_profile.budget"] = memory["budget"]

            timeline_service.add_event(

            report_id=report_id,

            event_type="budget",

            title="Budget Updated",

            description=f"Budget updated to {memory['budget']}"

            )

        if memory.get("location"):

            update_data["business_profile.location"] = memory["location"]

            timeline_service.add_event(

        report_id=report_id,

        event_type="location",

        title="Location Updated",

        description=f"Location changed to {memory['location']}"

        )

        if update_data:

            update_data["updated_at"] = datetime.utcnow()

            db.business_memory.update_one(

                {
                    "report_id": report_id
                },

                {
                    "$set": update_data
                }

            )
        print("Memory from AI:", memory)
        print("Update Data:", update_data)

        if memory.get("goal"):

            db.business_memory.update_one(

                {
                    "report_id": report_id
                },

                {
                    "$addToSet": {

                        "goals": memory["goal"]

                    }
                }

            )

        if memory.get("preference"):

            db.business_memory.update_one(

                {
                    "report_id": report_id
                },

                {
                    "$addToSet": {

                        "preferences": memory["preference"]

                    }
                }

            )

        if memory.get("note"):

            db.business_memory.update_one(

                {
                    "report_id": report_id
                },

                {
                    "$addToSet": {

                        "notes": memory["note"]

                    }
                }

            )

    def complete_milestone(
    self,
    report_id,
    title,
    user_id
    ):
     
     print("complete_milestone() called:", title)
     db.business_memory.update_one(

        {   "user_id": user_id,
            "report_id": report_id
        },

        {
            "$addToSet": {
                "completed": title
            },

            "$set": {
                "updated_at": datetime.utcnow()
            }

        },

        upsert=True

    )

    # ------------------------------
    # Add Timeline Event
    # ------------------------------
     print("Calling Timeline...")
     timeline_service.add_event(

        report_id=report_id,

        event_type="milestone",

        title="Milestone Completed",

        description=title

    )

     print("Timeline Saved")

business_memory_service = BusinessMemoryService()