from pydantic import BaseModel, ConfigDict, Field
class AuthorCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)

class AuthorOut(AuthorCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author_id: int
    copies: int = Field(default=1, ge=1)

class BookOut(BaseModel):
    id: int
    title: str
    copies: int
    author: AuthorOut
    model_config = ConfigDict(from_attributes=True)