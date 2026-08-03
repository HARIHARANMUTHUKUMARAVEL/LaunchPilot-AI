from fastapi import APIRouter, Depends
from pydantic import BaseModel

from services.chat_service import chat_service
from utils.dependencies import get_current_user

router = APIRouter()


class AgentChatRequest(BaseModel):

    report_id: str
    agent: str
    question: str


@router.post("/agent-chat")
def agent_chat(
    request: AgentChatRequest,
    current_user=Depends(get_current_user)
):

    return chat_service.ask_agent(

        report_id=request.report_id,

        agent=request.agent,

        question=request.question,

        user_id=current_user["_id"]

    )