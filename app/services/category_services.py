from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from uuid import uuid4

from app.repositories.category_repositories import CategoryRepository
from app.core.system_categories import SYSTEM_CATEGORIES


def service_get_all_categories(user_id: str, db: Session):
    repo = CategoryRepository(db=db)
    
    return repo.get_for_user(user_id=user_id)


def service_get_category(user_id: str, category_name: str, db: Session):
    repo = CategoryRepository(db=db)

    category = repo.get_by_name(category_name=category_name)

    if not category:
        raise HTTPException(
            status_code=404, 
            detail="Category not found"
        )
    
    if category.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="You do not own this category"
        )


    return category


def service_add_category(category_name: str, color: str, user_id: str, db: Session):
    repo = CategoryRepository(db=db)

    exists_category = repo.get_by_name(category_name=category_name)

    if exists_category and exists_category.user_id == user_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Existing category"
        )

    category = {
        "id": str(uuid4()),
        "user_id": user_id,
        "name": category_name,
        "color": color, 
        "is_system": False
    }

    repo.create(category_data=category)
    
    
    return {"msg": "Category created successfully"}
    

def service_delete_category(user_id: str, category_name: str, db: Session):
    repo = CategoryRepository(db=db)

    category = repo.get_by_name(category_name=category_name)

    if category.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="You do not own this category"
        )

    repo.delete(category_name=category_name)

    return {"msg": "Category deleted successfully"}


def seed_system_categories(db: Session):
    repo = CategoryRepository(db)
    for cat in SYSTEM_CATEGORIES:
        
        existing = repo.get_system_by_name(cat["name"])
        if not existing:
            repo.create({
                "id": str(uuid4()),
                "user_id": None,
                "name": cat["name"],
                "color": cat["color"],
                "is_system": True,
            })