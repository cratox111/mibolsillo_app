from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from decimal import Decimal
from uuid import uuid4

from app.repositories.expense_repositories import ExpenseRepository
from app.repositories.category_repositories import CategoryRepository


def service_get_all_expense(user_id: str, db: Session):
    repo = ExpenseRepository(db=db)
    
    return repo.get_for_user(user_id=user_id)


def service_get_expense_for_month(month: str, user_id: str, db: Session):
    repo = ExpenseRepository(db=db)

    expense_list = repo.get_for_user(user_id=user_id)
    expense_list_of_month = []

    for e in expense_list:
        expense = str(e.date)
        if expense[0:7] == month:
            expense_list_of_month.append(e)

    if not expense_list_of_month:
        return {"msg": "no expenses this month"}
    
    return expense_list_of_month



def service_get_expense(user_id: str, expense_id: str, db: Session):
    repo = ExpenseRepository(db=db)

    expense = repo.get_by_id(expense_id=expense_id)

    if not expense:
        raise HTTPException(
            status_code=404, 
            detail="Expense not found"
        )
    
    if expense.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="You do not own this Expense"
        )


    return expense


def service_create_expense(amount: Decimal, note: str, date: datetime, user_id: str, category_name: str, db: Session):
    repo = ExpenseRepository(db=db)
    repo_ex = CategoryRepository(db=db)

    category_id = repo_ex.get_by_name(category_name=category_name)

    if not category_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    data_expense = {
        "id": str(uuid4()),
        "amount": amount,
        "note": note,
        "date": date,
        "user_id": user_id,
        "category_id": category_id.id
    }

    repo.create(expense_data=data_expense)

    return {"msg": "Creado"}





def service_delete_expense(user_id: str, expense_id: str, db: Session):
    repo = ExpenseRepository(db=db)

    expense = repo.get_by_id(expense_id=expense_id)

    if not expense:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Expense not found")
    
    if expense.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="You do not own this Expense"
        )


    repo.delete(expense_id=expense_id)

    return {"msg": "Expense deleted successfully"}
