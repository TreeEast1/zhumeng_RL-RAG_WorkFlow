from fastapi import APIRouter

from app.schemas.training import TrainingConfigResponse
from app.services.training_service import TrainingService

router = APIRouter()


@router.get("/config", response_model=TrainingConfigResponse)
def get_training_config() -> TrainingConfigResponse:
    return TrainingService().get_training_overview()
