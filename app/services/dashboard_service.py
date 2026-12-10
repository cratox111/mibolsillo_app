from sqlalchemy.orm import Session
from datetime import date

from app.repositories.expense_repositories import ExpenseRepository
from app.repositories.savings_goal_repositories import SavingsGoalRepository


def get_savingsgoal(user_id: str, db: Session):
    repo_savingsgoal = SavingsGoalRepository(db=db)

    savingsgoal_list = repo_savingsgoal.get_for_user(user_id=user_id)
    month = str(date.today())

    savingsgoal_of_month = None

    for s in savingsgoal_list:
        savingsgoal = str(s.month)
        if savingsgoal[0:7] == month[0:7]:
            savingsgoal_of_month = s

    return savingsgoal_of_month


def total_expenses_for_the_month(user_id: str, db: Session):
    repo = ExpenseRepository(db=db)
    
    expense_list = repo.get_for_user(user_id=user_id)
    total_expenses_moth = 0
    month = str(date.today())

    for e in expense_list:
        expense = str(e.date)
        if expense[0:7] == month[0:7]:
            total_expenses_moth += e.amount

    return total_expenses_moth


def services_dashboard(user_id: str, db: Session):
    month = str(date.today())
    goal = get_savingsgoal(user_id=user_id, db=db)

    return {
        "month": month,
        "total_expenses": total_expenses_for_the_month(user_id=user_id, db=db),
        "savingsgoal": goal.target_amount if goal else None
    }