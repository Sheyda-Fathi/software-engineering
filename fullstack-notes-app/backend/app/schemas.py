from pydantic import BaseModel,Field
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8, max_length=128)

class NoteData(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(max_length=5000)


class NoteOut(NoteData):
    id: int