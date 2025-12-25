from pydantic import BaseModel

class UserStoreSchema(BaseModel):
    username: str
    full_name: str
    hashed_password: str

class UserUpdateSchema(BaseModel):
    username: str | None = None
    full_name: str | None = None
    hashed_password: str | None = None

class UserReadSchema(BaseModel):
    id: int
    username: str
    full_name: str

    model_config = {"from_attributes": True}

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"