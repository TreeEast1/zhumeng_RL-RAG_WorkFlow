from fastapi import APIRouter

from app.schemas.evaluation import EvaluationConfigResponse
from app.services.evaluation_service import EvaluationService

router = APIRouter()


@router.get("/config", response_model=EvaluationConfigResponse)
def get_evaluation_config() -> EvaluationConfigResponse:
    return EvaluationService().get_evaluation_overview()
