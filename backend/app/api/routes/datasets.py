from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.db.session import get_session
from app.schemas.dataset import StructuredImportRequest, StructuredImportResponse
from app.services.dataset_service import DatasetService

router = APIRouter()


@router.post("/import-structured", response_model=StructuredImportResponse)
def import_structured_dataset(
    payload: StructuredImportRequest,
    session: Session = Depends(get_session),
) -> StructuredImportResponse:
    service = DatasetService(session)
    return service.import_structured(payload)
