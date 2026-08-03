from fastapi import APIRouter
from pydantic import BaseModel

from services.business_memory_update_service import (
    business_memory_update_service
)

router = APIRouter(prefix="/business-memory", tags=["Business Memory"])


class BusinessMemoryUpdateRequest(BaseModel):
    report_id: str
    field: str
    value: str


@router.post("/update")
def update_business_memory(request: BusinessMemoryUpdateRequest):
    return business_memory_update_service.update_field(
        report_id=request.report_id,
        field=request.field,
        value=request.value
    )