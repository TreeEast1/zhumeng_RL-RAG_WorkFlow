from pydantic import BaseModel


class KnowledgeItem(BaseModel):
    id: int
    school_name: str
    year: int
    province: str
    school_mode: str
    admission_mode: str
    before_score_exam: bool
    entry_score_type: str
    official_link: str | None = None
    source: str | None = None


class KnowledgeListResponse(BaseModel):
    items: list[KnowledgeItem]
