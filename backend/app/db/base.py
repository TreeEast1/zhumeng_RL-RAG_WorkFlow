import csv
from pathlib import Path

from sqlmodel import SQLModel, Session, select

from app.core.config import get_settings
from app.db.models import QARecord, RuleConfig, SchoolMajor, SchoolPolicy  # noqa: F401
from app.db.session import engine


def init_db() -> None:
    settings = get_settings()
    db_path = settings.project_root / "backend_data"
    db_path.mkdir(parents=True, exist_ok=True)
    SQLModel.metadata.create_all(engine)
    _seed_demo_records_if_needed(settings.project_root)


def _seed_demo_records_if_needed(project_root: Path) -> None:
    with Session(engine) as session:
        existing_policy = session.exec(select(SchoolPolicy)).first()
        if existing_policy:
            return

        policy_path = project_root / "data" / "examples" / "sample_school_policy.csv"
        major_path = project_root / "data" / "examples" / "sample_major_table.csv"

        for row in _read_csv(policy_path):
            session.add(SchoolPolicy(**row))
        for row in _read_csv(major_path):
            session.add(SchoolMajor(**row))

        session.commit()


def _read_csv(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows: list[dict] = []
        for row in reader:
            normalized = {
                key: _coerce_value(value)
                for key, value in row.items()
            }
            rows.append(normalized)
        return rows


def _coerce_value(value: str | None) -> str | int | bool | None:
    if value is None or value == "":
        return None
    lowered = value.lower()
    if lowered in {"true", "false"}:
        return lowered == "true"
    if value.isdigit():
        return int(value)
    return value
