from pydantic import BaseModel, EmailStr
from datetime import datetime


class CategoryCreate(BaseModel):
    name: str
    color: str


class CategoryResponse(BaseModel):
    id: str
    user_id: str
    name: str
    color: str
    created_at: datetime
    is_system: bool