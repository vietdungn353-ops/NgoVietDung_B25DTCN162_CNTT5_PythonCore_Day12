from sqlalchemy.orm import Session
from models.author_model import AuthorModel
from schemas.author_schema import AuthorCreateSchema


def create_author(author_in: AuthorCreateSchema, db: Session):
    author = AuthorModel(
        name=author_in.name,
        email=author_in.email,
        bio=author_in.bio
    )

    db.add(author)
    db.commit()
    db.refresh(author)

    return author


def get_authors(db: Session):
    return db.query(AuthorModel).all()


def get_author(author_id: int, db: Session):
    return db.query(AuthorModel).filter(
        AuthorModel.id == author_id
    ).first()
