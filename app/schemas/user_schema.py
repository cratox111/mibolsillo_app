from pydantic import BaseModel, EmailStr, ConfigDict, computed_field, Field
from datetime import datetime
from typing import List, Any


class UserBase(BaseModel):
    name: str
    last_name: str
    email: EmailStr


class UserCreate(UserBase):
    password: str


class UserResponse(BaseModel):
    id: str
    name: str
    last_name: str
    email: EmailStr
    is_active: bool
    is_verified: bool
    created_at: datetime

    # Relaciones internas (no salen en el JSON final)
    category: List[Any] = Field(default_factory=list, exclude=True)
    expense: List[Any] = Field(default_factory=list, exclude=True)
    saving: List[Any] = Field(default_factory=list, exclude=True)

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def category_ids(self) -> List[str]:
        return [c.id for c in self.category]

    @computed_field
    @property
    def expense_ids(self) -> List[str]:
        return [e.id for e in self.expense]

    @computed_field
    @property
    def saving_ids(self) -> List[str]:
        return [s.id for s in self.saving]