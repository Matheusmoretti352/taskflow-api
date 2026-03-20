from pydantic import BaseModel, Field

class TaskCreate(BaseModel):
    title: str = Field(min_length=3)

class TaskResponse(BaseModel):
    id: int
    title: str
    done: bool

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str