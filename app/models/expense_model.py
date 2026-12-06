from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Boolean, DateTime, ForeignKey, Float
from datetime import datetime

from app.core.db import Base


class Expense(Base):
    __tablename__ = 'expenses'

    id: Mapped[str] = mapped_column(primary_key=True)

    amount: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        unique=False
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


    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=True)
    category_id: Mapped[str] = mapped_column(ForeignKey("categories.id"), nullable=True)
    

    category: Mapped["Category"] = relationship(back_populates="expense")
    user: Mapped["User"] = relationship(back_populates="expense")
