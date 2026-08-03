from pydantic import BaseModel


class Suggestion(BaseModel):

    field: str

    current_value: str

    suggested_value: str

    reason: str

    priority: str