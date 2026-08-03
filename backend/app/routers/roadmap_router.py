from fastapi import APIRouter
from pydantic import BaseModel

from services.report_service import report_service
from services.milestone_service import milestone_service
from services.roadmap_chat_service import roadmap_chat_service

router = APIRouter()


class ChatRequest(BaseModel):

    report_id: str
    message: str


@router.post("/roadmap/chat")
def roadmap_chat(request: ChatRequest):

    report = report_service.get_report(
        request.report_id
    )

    milestones = milestone_service.get_milestones(
        request.report_id
    )

    reply = roadmap_chat_service.chat(

        report,
        milestones,
        request.message

    )

    return {
        "reply": reply
    }