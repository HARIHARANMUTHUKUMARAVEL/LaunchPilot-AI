from database.mongodb import db
from datetime import datetime
from bson import ObjectId


class ChangeService:

    def save_change(self, change):

        change["status"] = "pending"

        change["created_at"] = datetime.utcnow()

        result = db.change_requests.insert_one(
            change
        )

        return str(result.inserted_id)

    def get_changes(self, report_id):

        changes = list(

            db.change_requests.find(
                {
                    "report_id": report_id,
                    "status": "pending"
                }
            )

        )

        for change in changes:

            change["_id"] = str(
                change["_id"]
            )

        return changes

    def update_status(
        self,
        change_id,
        status
    ):

        print("=" * 50)
        print("Change ID:", change_id)
        print("Status:", status)

        result = db.change_requests.update_one(

            {
                "_id": ObjectId(change_id)
            },

            {
                "$set": {
                    "status": status
                }
            }

        )

        print(
            "Matched Count:",
            result.matched_count
        )

        print(
            "Modified Count:",
            result.modified_count
        )

        print("=" * 50)

        return True

    def get_change(
        self,
        change_id
    ):

        change = db.change_requests.find_one(

            {
                "_id": ObjectId(change_id)
            }

        )

        if change:

            change["_id"] = str(
                change["_id"]
            )

        return change


change_service = ChangeService()