from fastapi import APIRouter, Depends
from services.business_health_service import business_health_service
from utils.dependencies import get_current_user

router = APIRouter()


@router.get("/business-health/{report_id}")
def get_business_health(
    report_id: str,
    current_user=Depends(get_current_user)
):

    return business_health_service.get_health(
        report_id,
        current_user["_id"]
    )