import csv
from pathlib import Path

from sqlmodel import Session

from app.core.config import get_settings
from app.db.models import RuleConfig, SchoolMajor, SchoolPolicy
from app.schemas.dataset import StructuredImportRequest, StructuredImportResponse


class DatasetService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.settings = get_settings()

    def import_structured(self, payload: StructuredImportRequest) -> StructuredImportResponse:
        file_path = Path(payload.file_path)
        if not file_path.is_absolute():
            file_path = self.settings.project_root / payload.file_path

        rows = self._read_csv(file_path)
        imported_rows = 0

        if payload.dataset_type == "school_policy":
            for row in rows:
                self.session.add(SchoolPolicy(**row))
                imported_rows += 1
        elif payload.dataset_type == "school_major":
            for row in rows:
                self.session.add(SchoolMajor(**row))
                imported_rows += 1
        elif payload.dataset_type == "rule_config":
            for row in rows:
                self.session.add(RuleConfig(**row))
                imported_rows += 1
        else:
            raise ValueError(f"Unsupported dataset_type: {payload.dataset_type}")

        self.session.commit()
        return StructuredImportResponse(
            dataset_type=payload.dataset_type,
            imported_rows=imported_rows,
            message="结构化数据导入完成。",
        )

    @staticmethod
    def _read_csv(path: Path) -> list[dict]:
        with path.open("r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows: list[dict] = []
            for row in reader:
                normalized = {
                    key: DatasetService._coerce_value(value)
                    for key, value in row.items()
                }
                rows.append(normalized)
        return rows

    @staticmethod
    def _coerce_value(value: str | None) -> str | int | bool | None:
        if value is None or value == "":
            return None
        lowered = value.lower()
        if lowered in {"true", "false"}:
            return lowered == "true"
        if value.isdigit():
            return int(value)
        return value
