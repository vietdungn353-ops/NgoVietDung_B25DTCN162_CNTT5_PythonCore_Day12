from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas.author_schema import AuthorCreateSchema, AuthorResponseSchema
from services.author_service import create_author, get_authors, get_author

router = APIRouter(prefix="/api/v1/authors", tags=["Authors"])


@router.post("", response_model=AuthorResponseSchema, status_code=201)
def add_author(author: AuthorCreateSchema, db: Session = Depends(get_db)):
    return create_author(author, db)


@router.get("", response_model=list[AuthorResponseSchema])
def get_all_authors(db: Session = Depends(get_db)):
    return get_authors(db)


@router.get("/{author_id}", response_model=AuthorResponseSchema)
def get_author_by_id(author_id: int, db: Session = Depends(get_db)):
    return get_author(author_id, db)
