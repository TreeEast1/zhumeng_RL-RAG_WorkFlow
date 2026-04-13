from pydantic import BaseModel, Field


class StructuredImportRequest(BaseModel):
    dataset_type: str = Field(..., description="school_policy 或 school_major")
    file_path: str = Field(..., description="CSV 文件绝对路径或仓库内相对路径")


class StructuredImportResponse(BaseModel):
    dataset_type: str
    imported_rows: int
    message: str
