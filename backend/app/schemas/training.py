from pydantic import BaseModel


class TrainingConfigResponse(BaseModel):
    pipeline_name: str
    train_dataset: str
    output_dir: str
    notes: str
