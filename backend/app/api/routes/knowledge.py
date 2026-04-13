from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.db.session import get_session
from app.schemas.knowledge import KnowledgeListResponse
from app.services.knowledge_service import KnowledgeService

router = APIRouter()


@router.get("/list", response_model=KnowledgeListResponse)
def list_knowledge(session: Session = Depends(get_session)) -> KnowledgeListResponse:
    service = KnowledgeService(session)
    return KnowledgeListResponse(items=service.list_policies())
