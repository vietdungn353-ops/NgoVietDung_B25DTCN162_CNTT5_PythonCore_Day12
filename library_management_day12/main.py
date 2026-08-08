from fastapi import FastAPI

from database import Base, engine
from models.author_model import AuthorModel
from models.book_model import BookModel

from routers.author_router import router as author_router
from routers.book_router import router as book_router


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(author_router)
app.include_router(book_router)
