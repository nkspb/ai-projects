from pydantic import BaseModel, ConfigDict

class IncidentReport(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid" # reject unexpected fields
    )

    summary: str
    observed_failure: str
    possible_causes: list[str]
    evidence: list[str]
    next_steps: list[str]