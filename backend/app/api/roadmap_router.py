from fastapi import APIRouter, Depends
from pydantic import BaseModel

from services.roadmap_service import roadmap_service
from utils.dependencies import get_current_user

router = APIRouter()


class NextLevelRequest(BaseModel):
    report_id: str


@router.post("/roadmap/generate-next-level")
def generate_next_level(
    request: NextLevelRequest,
    current_user=Depends(get_current_user)
):

    level = roadmap_service.generate_next_level(
        request.report_id,
        current_user["_id"]
    )

    return {
        "message": "Next level generated successfully",
        "current_level": level
    }