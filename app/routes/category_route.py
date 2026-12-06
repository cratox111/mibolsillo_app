from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import oauth
from app.core.db import get_db
from app.core.security import get_user_of_token
from app.schemas.category_schema import CategoryCreate, CategoryResponse
from app.services.category_services import service_add_category, service_get_all_categories, service_get_category, service_delete_category


router = APIRouter(prefix="/categories", tags=["category"])


@router.get(path="/")
async def get_all_categories(token: str = Depends(oauth), db: Session = Depends(get_db)):
    return service_get_all_categories(
        user_id=get_user_of_token(token=token), 
        db=db
    )


@router.get(path="/{category_name}")
async def get_category(category_name: str, token: str = Depends(oauth), db: Session = Depends(get_db)):
    return service_get_category(
        category_name=category_name, 
        user_id=get_user_of_token(token=token), 
        db=db
    )


@router.post(path="/", status_code=201)
async def add_category(date_category: CategoryCreate, token: str = Depends(oauth), db: Session = Depends(get_db)):
    return service_add_category(
        category_name=date_category.name,
        color=date_category.color,
        user_id=get_user_of_token(token=token),
        db=db
    )


@router.delete(path="/")
async def delete_category(category_name: str, token: str = Depends(oauth), db: Session = Depends(get_db)):
    return service_delete_category(
        category_name=category_name, 
        user_id=get_user_of_token(token=token),
        db=db
    )