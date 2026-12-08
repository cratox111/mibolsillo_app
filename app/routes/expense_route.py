from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import oauth
from app.core.db import get_db
from app.core.security import get_user_of_token
from app.services.expense_services import service_create_expense, service_get_expense, service_get_all_expense, service_delete_expense
from app.schemas.expense_schema import ExpenseCreate

router = APIRouter(prefix="/expense", tags=["Expense"])


@router.get("/")
async def router_get_all_category(token: Session = Depends(oauth), db: Session = Depends(get_db)):
    return service_get_all_expense(
        user_id=get_user_of_token(token=token),
        db=db
    )


@router.get("/{expense_id}")
async def router_get_category(expense_id: str, token: Session = Depends(oauth), db: Session = Depends(get_db)):
    return service_get_expense(
        user_id=get_user_of_token(token=token),
        expense_id=expense_id,
        db=db
    )


@router.post("/")
async def router_create_expense(data: ExpenseCreate, token: Session = Depends(oauth), db: Session = Depends(get_db)):
    return service_create_expense(
        amount=data.amount,
        note=data.note,
        date=data.date,
        category_name=data.category_name,
        user_id=get_user_of_token(token=token),
        db=db
    )


@router.delete("/{expense_id}")
async def router_get_category(expense_id: str, token: Session = Depends(oauth), db: Session = Depends(get_db)):
    return service_delete_expense(
        user_id=get_user_of_token(token=token),
        expense_id=expense_id,
        db=db
    )