from pydantic import BaseModel, Field


class QAAskRequest(BaseModel):
    question: str = Field(..., min_length=2)


class ExtractedSlots(BaseModel):
    province: str | None = None
    year: int | None = None
    school: str | None = None
    major: str | None = None
    score_type: str | None = None


class QAAskResponse(BaseModel):
    answer: str
    clarification_needed: bool
    clarification_question: str | None = None
    structured_hint: str | None = None
    warning: str | None = None
    extracted_slots: ExtractedSlots
    references: list[str] = []
