from datetime import datetime
from database.mongodb import db


class KnowledgeGraphService:

    def update_graph(
        self,
        report_id,
        memory
    ):

        graph = {

            "report_id": report_id,

            "business": memory.get("business_name"),

            "budget": memory.get("budget"),

            "location": memory.get("location"),

            "goals": memory.get("goals", []),

            "completed": memory.get("completed", []),

            "pending": memory.get("pending", []),

            "preferences": memory.get("preferences", []),

            "notes": memory.get("notes", []),

            "updated_at": datetime.utcnow()

        }

        db.knowledge_graph.update_one(

            {
                "report_id": report_id
            },

            {
                "$set": graph
            },

            upsert=True

        )

        return graph


knowledge_graph_service = KnowledgeGraphService()