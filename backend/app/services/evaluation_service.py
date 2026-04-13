from pathlib import Path

import yaml

from app.core.config import get_settings
from app.schemas.evaluation import EvaluationConfigResponse


class EvaluationService:
    def get_evaluation_overview(self) -> EvaluationConfigResponse:
        path = get_settings().project_root / "configs" / "evaluation.yaml"
        with path.open("r", encoding="utf-8") as file:
            config = yaml.safe_load(file)
        return EvaluationConfigResponse(**config)
