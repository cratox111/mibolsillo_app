from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Boolean, DateTime, ForeignKey
from datetime import datetime

from app.core.db import Base


class Category(Base):
    __tablename__ = 'categories'

    id: Mapped[str] = mapped_column(String, primary_key=True)

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=True)

    name: Mapped[str] = mapped_column(
        String,
        nullable=False,
        unique=False
    )

    color: Mapped[str] = mapped_column(
        String,
        nullable=True,
        unique=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    is_system: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    user: Mapped["User"] = relationship(back_populates="category")
    expense: Mapped["Expense"] = relationship(back_populates="category")
    



