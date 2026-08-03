from pydantic import BaseModel


class ChangeRequest(BaseModel):

    report_id: str

    agent: str

    field: str

    old_value: str

    new_value: str

    reason: str