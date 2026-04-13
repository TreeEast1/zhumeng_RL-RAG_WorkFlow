from pathlib import Path

import yaml

from app.core.config import get_settings
from app.schemas.training import TrainingConfigResponse


class TrainingService:
    def get_training_overview(self) -> TrainingConfigResponse:
        path = get_settings().project_root / "configs" / "training.yaml"
        with path.open("r", encoding="utf-8") as file:
            config = yaml.safe_load(file)
        return TrainingConfigResponse(**config)
