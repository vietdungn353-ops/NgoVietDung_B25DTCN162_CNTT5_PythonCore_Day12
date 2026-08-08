from pydantic import BaseModel, EmailStr


class AuthorCreateSchema(BaseModel):
    name: str
    email: EmailStr
    bio: str | None = None


class AuthorResponseSchema(BaseModel):
    id: int
    name: str
    email: EmailStr
    bio: str | None = None

    class Config:
        from_attributes = True
