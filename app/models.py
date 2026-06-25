from typing import Literal
from pydantic import BaseModel, Field


class DiagnosisSchema(BaseModel):
    issue_type: Literal["UX", "Performance", "Bug", "Support", "Other"] = Field(
        description="Primary issue category mentioned in the review."
    )

    tone: Literal["angry", "frustrated", "disappointed", "calm"] = Field(
        description="Dominant emotional tone expressed by the user."
    )

    urgency: Literal["low", "medium", "high"] = Field(
        description="Urgency based on severity of the reported issue."
    )
