from pydantic import BaseModel
from decimal import Decimal

from datetime import datetime

class ExpenseCreate(BaseModel):
    amount: Decimal
    note: str
    date: datetime
    category_name: str