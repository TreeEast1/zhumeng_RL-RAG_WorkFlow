from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.db.session import get_session
from app.schemas.qa import QAAskRequest, QAAskResponse
from app.services.qa_service import QAService

router = APIRouter()


@router.post("/ask", response_model=QAAskResponse)
def ask_question(payload: QAAskRequest, session: Session = Depends(get_session)) -> QAAskResponse:
    service = QAService(session)
    return service.ask(payload)
