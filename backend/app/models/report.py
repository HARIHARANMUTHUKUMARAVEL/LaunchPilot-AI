from fastapi import APIRouter
from services.report_service import report_service

router = APIRouter()


@router.get("/report/{report_id}")
def get_report(report_id: str):

    report = report_service.get_report(
        report_id
    )

    return report