from datetime import datetime

from database.mongodb import db

from agents.roadmap_chat_agent import roadmap_chat_agent
from services.report_service import report_service
from services.roadmap_service import roadmap_service
from services.milestone_service import milestone_service
from services.business_memory_service import business_memory_service
from services.knowledge_graph_service import knowledge_graph_service

class RoadmapChatService:

    def __init__(self):

        self.collection = db.roadmap_chats

    def chat(self, report_id, user_message, user_id):

        # Get Business Report
        report = report_service.get_report(report_id, user_id)

        # Get Current Level
        current_level = roadmap_service.get_current_level(report_id)

        # Get Business Memory
        memory = business_memory_service.get_memory(report_id, user_id)

        # Get Milestones
        milestones = milestone_service.get_milestones(report_id)
        print("Milestones:", milestones)

        completed = []
        pending = []

        for milestone in milestones:

            if milestone["status"] == "completed":
                completed.append(milestone["title"])
            else:
                pending.append(milestone["title"])

        # Get Chat History
        chat_history = list(
            self.collection.find(
                {"report_id": report_id},
                {"_id": 0}
            )
        )

        # Save User Message
        self.collection.insert_one({

            "report_id": report_id,
            "role": "user",
            "message": user_message,
            "created_at": datetime.utcnow()

        })

        # AI Response
        ai_response = roadmap_chat_agent.chat(
         
            report,
            memory,
            current_level,
            completed,
            pending,
            chat_history,
            user_message

        )

        print("AI Response:", ai_response)
         
        # Execute Actions
        self.execute_actions(

            report_id,
            current_level,
            ai_response.get("actions", []),
            user_id

        )

        # Update Business Memory
        business_memory_service.update_memory(
            report_id=report_id,
            user_id=user_id,
            memory=ai_response.get("memory", {})
        )
        # Refresh latest memory
        latest_memory = business_memory_service.get_memory(report_id,user_id)

        # Update Knowledge Graph
        knowledge_graph_service.update_graph(

             report_id,
             latest_memory
        
        )
        # Return the latest memory to the frontend
        ai_response["memory"] = latest_memory

        # Save AI Response
        self.collection.insert_one({

            "report_id": report_id,
            "role": "assistant",
            "message": ai_response["reply"],
            "actions": ai_response.get("actions", []),
            "created_at": datetime.utcnow()

        })

        
        return ai_response

    def execute_actions(
        self,
        report_id,
        current_level,
        actions,
        user_id
    ):

        for action in actions:

            action_type = action.get("type")

            if action_type == "complete":

                milestone_service.complete_by_title(

                    report_id,
                    action["title"],
                    user_id

                )
                business_memory_service.complete_milestone(

                    report_id,
                    action["title"],
                    user_id

                ) 

            elif action_type == "add":

                milestone_service.add_milestone(

                    report_id=report_id,
                    level=current_level,
                    title=action["title"],
                    description=action["description"],
                    priority=action["priority"],
                    user_id=user_id

                )

            elif action_type == "remove":

                milestone_service.remove_by_title(

                    report_id,
                    action["title"],
                    user_id

                )

            elif action_type == "update_priority":

                milestone_service.update_priority(

                    report_id,
                    action["title"],
                    action["priority"],
                    user_id

                )

            elif action_type == "reorder":

                milestone_service.reorder(

                    report_id,
                    action["title"],
                    action["order"],
                    user_id

                )


roadmap_chat_service = RoadmapChatService()