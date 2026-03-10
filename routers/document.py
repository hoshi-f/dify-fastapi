from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import Document
from schemas import DocumentCreate, DocumentResponse

router = APIRouter(prefix="/documents", tags=["documents"])


@router.get("", response_model=list[DocumentResponse])
def get_documents(db: Session = Depends(get_db)):
    return db.query(Document).all()


@router.post("", response_model=DocumentResponse)
def create_document(data: DocumentCreate, db: Session = Depends(get_db)):
    document = Document(
        category_id=data.category_id,
        title=data.title,
        content=data.content
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    return document