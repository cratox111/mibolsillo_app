from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import oauth
from app.core.db import get_db
from app.core.security import get_user_of_token
from app.services.expense_services import service_create_expense, service_get_expense, service_get_all_expense, service_delete_expense, service_get_expense_for_month
from app.schemas.expense_schema import ExpenseCreate

router = APIRouter(prefix="/expense", tags=["Expense"])


@router.get("/")
async def router_get_all_category(token: str = Depends(oauth), db: Session = Depends(get_db)):
    return service_get_all_expense(
        user_id=get_user_of_token(token=token),
        db=db
    )


@router.get("/{expense_id}")
async def router_get_category(expense_id: str, token: str = Depends(oauth), db: Session = Depends(get_db)):
    return service_get_expense(
        user_id=get_user_of_token(token=token),
        expense_id=expense_id,
        db=db
    )


@router.get("/e/{month}")
async def router_get_category(month: str, token: str = Depends(oauth), db: Session = Depends(get_db)):
    return service_get_expense_for_month(
        user_id=get_user_of_token(token=token),
        month=month,
        db=db
    )


@router.post("/")
async def router_create_expense(data: ExpenseCreate, token: str = Depends(oauth), db: Session = Depends(get_db)):
    return service_create_expense(
        amount=data.amount,
        note=data.note,
        date=data.date,
        category_name=data.category_name,
        user_id=get_user_of_token(token=token),
        db=db
    )


@router.delete("/{expense_id}")
async def router_get_category(expense_id: str, token: str = Depends(oauth), db: Session = Depends(get_db)):
    return service_delete_expense(
        user_id=get_user_of_token(token=token),
        expense_id=expense_id,
        db=db
    )