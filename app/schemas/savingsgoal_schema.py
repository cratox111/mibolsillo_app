from pydantic import field_validator, BaseModel
from decimal import Decimal


class SavingsGoalCreate(BaseModel):
    month: str  # "2026-12"
    target_amount: Decimal

    @field_validator("month")
    @classmethod
    def validate_month(cls, v: str) -> str:
        # formato básico YYYY-MM
        if len(v) != 7 or v[4] != "-":
            raise ValueError("month debe ser YYYY-MM")
        year, month = v.split("-")
        if not (year.isdigit() and month.isdigit()):
            raise ValueError("month debe ser YYYY-MM")
        if not (1 <= int(month) <= 12):
            raise ValueError("mes inválido")
        return v