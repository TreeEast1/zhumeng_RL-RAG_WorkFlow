from pydantic import BaseModel


class EvaluationConfigResponse(BaseModel):
    eval_dataset: str
    metrics: list[str]
    output_dir: str
