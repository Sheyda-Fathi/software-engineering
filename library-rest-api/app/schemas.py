from pydantic import BaseModel,Field

class BookCreate(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    copies : int = Field(default=1,ge=1)

class Book(BookCreate):
    id:int