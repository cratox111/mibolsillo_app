from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from decimal import Decimal
from uuid import uuid4

from app.repositories.savings_goal_repositories import SavingsGoalRepository
from app.repositories.user_repositories import UserRepository



def services_get_all_savingsgoal(user_id: str, db: Session):
    repo = SavingsGoalRepository(db=db)

    return repo.get_for_user(user_id=user_id)


def services_add_savingsgoal(month: str, target_amount: Decimal, user_id: str, db: Session):
    repo = SavingsGoalRepository(db=db)
    repo_user = UserRepository(db=db)

    user = repo_user.get_by_id_with_relations(user_id=user_id)

    if target_amount < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST
        )

    for s in user.saving:
        if month[5:] == s.month[5:] and month[:4] == s.month[:4]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST
            )

    repo.create({
        "id": str(uuid4()),
        "month": month,
        "target_amount": target_amount,
        "user_id": user_id
    })

    return {"msg": "SavingsGoal creada"}




    