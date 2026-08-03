from fastapi import APIRouter
from pydantic import BaseModel

from services.change_service import (
    change_service
)
from services.business_memory_service import (
    business_memory_service
)

router = APIRouter()


class ChangeUpdate(BaseModel):

    change_id: str

    status: str


@router.get("/changes/{report_id}")
def get_changes(report_id):

    return change_service.get_changes(
        report_id
    )


@router.post("/change-status")
def change_status(
    data: ChangeUpdate
):

    change = change_service.get_change(
        data.change_id
    )

    if (
        change
        and
        data.status == "accepted"
    ):

        business_memory_service.update_field(

            change["report_id"],

            change["field"],

            change["suggested_value"]

        )

    change_service.update_status(

        data.change_id,

        data.status

    )

    return {

        "status": "success"

    }