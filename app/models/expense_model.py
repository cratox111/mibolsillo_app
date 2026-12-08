from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Boolean, DateTime, ForeignKey, Numeric
from decimal import Decimal
from datetime import datetime

from app.core.db import Base


class Expense(Base):
    __tablename__ = 'expenses'

    id: Mapped[str] = mapped_column(primary_key=True)

    amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), 
        nullable=False
    )
    
    note: Mapped[str] = mapped_column(
        String,
        nullable=True,
        unique=False
    )

    date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.utcnow
    )


    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    category_id: Mapped[str] = mapped_column(ForeignKey("categories.id"), nullable=False)
    

    category: Mapped["Category"] = relationship(back_populates="expense")
    user: Mapped["User"] = relationship(back_populates="expense")
