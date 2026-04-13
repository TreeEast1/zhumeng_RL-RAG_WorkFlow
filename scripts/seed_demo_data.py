import sys
from pathlib import Path

from sqlmodel import Session, select

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "backend"))

from app.db.base import init_db
from app.db.models import SchoolMajor, SchoolPolicy
from app.db.session import engine


def main() -> None:
    init_db()
    with Session(engine) as session:
        policy_count = len(session.exec(select(SchoolPolicy)).all())
        major_count = len(session.exec(select(SchoolMajor)).all())
    print(f"Seed completed. school_policy={policy_count}, school_major={major_count}")


if __name__ == "__main__":
    main()
