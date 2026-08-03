from fastapi import APIRouter, Depends

from services.report_service import report_service
from utils.dependencies import get_current_user

router = APIRouter()


@router.get("/report/{report_id}")
def get_report(
    report_id: str,
    current_user=Depends(get_current_user)
):
    return report_service.get_report(
        report_id,
        current_user["_id"]
    )


@router.get("/reports")
def list_reports(
    current_user=Depends(get_current_user)
):
    return report_service.get_user_reports(
        current_user["_id"]
    )