from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas.book_schema import BookCreateSchema, BookResponseSchema
from services.book_service import create_book, get_books, get_book

router = APIRouter(prefix="/api/v1/books", tags=["Books"])


@router.post("", response_model=BookResponseSchema, status_code=201)
def add_book(book: BookCreateSchema, db: Session = Depends(get_db)):
    return create_book(book, db)


@router.get("", response_model=list[BookResponseSchema])
def get_all_books(db: Session = Depends(get_db)):
    return get_books(db)


@router.get("/{book_id}", response_model=BookResponseSchema)
def get_book_by_id(book_id: int, db: Session = Depends(get_db)):
    return get_book(book_id, db)
