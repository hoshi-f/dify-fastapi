from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import SearchLog
from schemas import SearchLogCreate, SearchLogResponse

router = APIRouter(prefix="/search_logs", tags=["search_logs"])


@router.post("", response_model=SearchLogResponse)
def create_log(data: SearchLogCreate, db: Session = Depends(get_db)):

    log = SearchLog(
        query=data.query,
        category_id=data.category_id,
        result=data.result
    )

    db.add(log)
    db.commit()
    db.refresh(log)

    return log