from fastapi import APIRouter

from app.schemas.rule import ScoreValidationRequest, ScoreValidationResponse
from app.services.rule_service import RuleService

router = APIRouter()


@router.post("/validate-score", response_model=ScoreValidationResponse)
def validate_score(payload: ScoreValidationRequest) -> ScoreValidationResponse:
    service = RuleService()
    result = service.validate_score(payload.score_type, payload.score)
    return ScoreValidationResponse(**result)
