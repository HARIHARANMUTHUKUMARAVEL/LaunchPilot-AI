from fastapi import APIRouter, Depends
from pydantic import BaseModel

from services.milestone_service import milestone_service
from utils.dependencies import get_current_user

router = APIRouter()


@router.get("/milestones/{report_id}")
def get_milestones(
    report_id,
    current_user=Depends(get_current_user)
):

    return milestone_service.get_milestones(
        report_id
    )


class MilestoneRequest(BaseModel):

    milestone_id: str


@router.post("/complete-milestone")
def complete_milestone(
    request: MilestoneRequest,
    current_user=Depends(get_current_user)
):

    milestone_service.complete_milestone(
        request.milestone_id,
        current_user["_id"]
    )

    return {
        "status": "success"
    }