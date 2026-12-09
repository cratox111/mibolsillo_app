from typing import Optional
from sqlalchemy.orm import Session
from app.models.savings_goal_model import SavingsGoal


class SavingsGoalRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_for_user(self, user_id: str):
        return self.db.query(SavingsGoal).filter(SavingsGoal.user_id == user_id).all()

    def get_by_id(self, savings_goal_id: str) -> Optional[SavingsGoal]:
        return self.db.query(SavingsGoal).filter(SavingsGoal.id == savings_goal_id).first()

    def get_by_user_and_month(self, user_id: str, month: str) -> Optional[SavingsGoal]:
        return (
            self.db.query(SavingsGoal)
            .filter(SavingsGoal.user_id == user_id, SavingsGoal.month == month)
            .first()
        )

    def create(self, savings_goal_data: dict) -> SavingsGoal:
        db_savings_goal = SavingsGoal(**savings_goal_data)
        self.db.add(db_savings_goal)
        self.db.commit()
        self.db.refresh(db_savings_goal)
        return db_savings_goal

    def update(self, savings_goal_id: str, update_data: dict) -> Optional[SavingsGoal]:
        db_savings_goal = self.get_by_id(savings_goal_id=savings_goal_id)

        if not db_savings_goal:
            return None

        for field, value in update_data.items():
            setattr(db_savings_goal, field, value)

        self.db.commit()
        self.db.refresh(db_savings_goal)
        return db_savings_goal

    def delete(self, savings_goal_id: str) -> bool:
        db_savings_goal = self.get_by_id(savings_goal_id=savings_goal_id)

        if not db_savings_goal:
            return False

        self.db.delete(db_savings_goal)
        self.db.commit()
        return True