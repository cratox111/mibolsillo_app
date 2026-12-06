from typing import Optional
from sqlalchemy.orm import Session
from app.models.expense_model import Expense


class CategoryRepository:
    def __init__(self, db: Session):
        self.db = db


    def get_categories(self):
            return self.db.query(Expense).all()
        
    
    def get_by_id(self, expense_id: str) -> Optional[Expense]:
        return self.db.query(Expense).filter(Expense.id == expense_id).first()
    
    
    def get_by_name(self, expense_name: str) -> Optional[Expense]:
        return self.db.query(Expense).filter(Expense.name == expense_name).first()


    def create(self, user_data: dict) -> Expense:
        db_expense = Expense(**user_data)
        self.db.add(db_expense)
        self.db.commit()
        self.db.refresh(db_expense)
        return db_expense


    def update(self, expense_id: str, update_data: dict) -> Optional[Expense]:
            db_expense = self.get_by_id(category_id=expense_id)
    
            if not db_expense:
                return None
            
            for field, value in update_data.items():
                setattr(db_expense, field, value)
    
            self.db.commit()
            self.db.refresh(db_expense)
            return db_expense
    
    
    def delete(self, expense_name: str) -> bool:
        db_expense = self.get_by_name(expense_name=expense_name)

        if not db_expense:
            return False
        
        self.db.delete(db_expense)
        self.db.commit()
        return True