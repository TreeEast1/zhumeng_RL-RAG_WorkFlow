from pydantic import BaseModel, Field


class ScoreValidationRequest(BaseModel):
    score_type: str = Field(..., description="gaokao_raw / weighted_entry / composite_score")
    score: float = Field(..., ge=0, description="待校验分数")


class ScoreValidationResponse(BaseModel):
    valid: bool
    remark: str
    warning: str | None = None
