from bson import ObjectId
from database.mongodb import db


class BusinessMemoryUpdateService:

    def update_field(
        self,
        report_id,
        field,
        value
    ):

        db.reports.update_one(

            {
                "_id": ObjectId(report_id)
            },

            {
                "$set": {
                    field: value
                }
            }

        )

        return {
            "status": "success"
        }


business_memory_update_service = BusinessMemoryUpdateService()