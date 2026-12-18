from datetime import datetime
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
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8)

class UserOut(BaseModel):
    id: int
    username: str
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str
    
class LoanCreate(BaseModel):
    book_id: int

class LoanOut(BaseModel):
    id: int
    book: BookOut
    borrowed_at: datetime
    returned_at: datetime | None
    model_config = ConfigDict(from_attributes=True)