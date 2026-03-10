from pydantic import BaseModel
from datetime import datetime


# categories

class CategoryCreate(BaseModel):
    name: str


class CategoryResponse(BaseModel):
    id: int
    name: str
    created_at: datetime

    class Config:
        from_attributes = True


# documents

class DocumentCreate(BaseModel):
    category_id: int
    title: str
    content: str


class DocumentResponse(BaseModel):
    id: int
    category_id: int
    title: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


# search_logs

class SearchLogCreate(BaseModel):
    query: str
    category_id: int | None = None
    result: int


class SearchLogResponse(BaseModel):
    id: int
    query: str
    category_id: int | None
    result: int
    created_at: datetime

    class Config:
        from_attributes = True