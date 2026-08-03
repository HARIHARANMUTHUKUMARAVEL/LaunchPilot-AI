from fastapi import APIRouter, Depends
from pydantic import BaseModel

from agents.orchestrator_agent import orchestrator_agent
from utils.dependencies import get_current_user

router = APIRouter()


class BusinessRequest(BaseModel):
    business_name: str
    location: str
    budget: int


@router.post("/business-plan")
def generate_business_plan(
    request: BusinessRequest,
    current_user=Depends(get_current_user)
):

    report = orchestrator_agent.generate_business_report(
        business_name=request.business_name,
        location=request.location,
        budget=request.budget,
        user_id=current_user["_id"]
    )

    return {
        "status": "success",
        "report": report
    }