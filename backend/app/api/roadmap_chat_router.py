from fastapi import APIRouter, Depends
from pydantic import BaseModel

from services.roadmap_chat_service import roadmap_chat_service
from utils.dependencies import get_current_user


router = APIRouter()


class RoadmapChatRequest(BaseModel):
    report_id: str
    message: str


@router.post("/roadmap/chat")
def roadmap_chat(
    request: RoadmapChatRequest,
    current_user=Depends(get_current_user)
):

    response = roadmap_chat_service.chat(
        report_id=request.report_id,
        user_message=request.message,
        user_id=current_user["_id"]
    )

    return response