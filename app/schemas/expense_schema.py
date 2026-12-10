from pydantic import BaseModel
from decimal import Decimal

from datetime import date

class ExpenseCreate(BaseModel):
    amount: Decimal
    note: str | None = None
    date: date
    category_name: str