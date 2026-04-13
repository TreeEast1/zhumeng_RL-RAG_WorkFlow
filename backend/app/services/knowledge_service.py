from sqlmodel import Session, select

from app.db.models import SchoolPolicy
from app.schemas.knowledge import KnowledgeItem


class KnowledgeService:
    def __init__(self, session: Session) -> None:
        self.session = session

    def list_policies(self) -> list[KnowledgeItem]:
        records = self.session.exec(select(SchoolPolicy).order_by(SchoolPolicy.year.desc())).all()
        return [KnowledgeItem.model_validate(item.model_dump()) for item in records]
