from fastapi import APIRouter
from pydantic import BaseModel

from agents.orchestrator_agent import orchestrator_agent

router = APIRouter(
    prefix="/command-center",
    tags=["Command Center"]
)


class CommandRequest(BaseModel):

    business_name: str
    location: str
    budget: float
    query: str


@router.post("/")

def ask_ai(request: CommandRequest):

    return orchestrator_agent.ask_agents(

        business_name=request.business_name,

        location=request.location,

        budget=request.budget,

        user_query=request.query

    )