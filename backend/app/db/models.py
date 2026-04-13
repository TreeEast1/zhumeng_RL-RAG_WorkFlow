from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class SchoolPolicy(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    school_name: str
    year: int
    province: str
    school_mode: str
    admission_mode: str
    before_score_exam: bool = False
    entry_score_type: str
    official_link: Optional[str] = None
    source: Optional[str] = None


class SchoolMajor(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    school_name: str
    year: int
    province: str
    major_name: str
    subject_requirements: str
    enrollment_scope: Optional[str] = None
    official_link: Optional[str] = None
    source: Optional[str] = None


class QARecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    question: str
    answer: str
    province: Optional[str] = None
    year: Optional[int] = None
    school: Optional[str] = None
    clarification_needed: bool = False
    warning: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


class RuleConfig(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    rule_name: str
    rule_type: str
    enabled: bool = True
    content: str
