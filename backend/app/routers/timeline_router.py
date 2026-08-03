from fastapi import APIRouter

from services.timeline_service import timeline_service

router = APIRouter()


@router.get("/timeline/{report_id}")
def get_timeline(report_id: str):

    return timeline_service.get_timeline(report_id)