from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Numeric, String
from decimal import Decimal

from app.core.db import Base


class SavingsGoal(Base):
    __tablename__ = 'savingsgoal'

    id: Mapped[str] = mapped_column(primary_key=True)

    month: Mapped[str] = mapped_column(String(7), nullable=False)

    target_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)

    user: Mapped["User"] = relationship(back_populates="saving")