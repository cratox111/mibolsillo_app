from pydantic import BaseModel

from datetime import datetime

class ExpenseCreate(BaseModel):
    amount: float
    note: str
    date: datetime
    category_name: str