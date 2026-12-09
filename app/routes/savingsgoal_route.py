from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import oauth
from app.core.db import get_db
from app.core.security import get_user_of_token
from app.services.savingsgoal_services import services_add_savingsgoal
from app.schemas.savingsgoal_service import SavingsGoalCreate

router = APIRouter(prefix="/savingsgoal", tags=["savingsgoal"])

@router.post("/")
async def router_add_saving(data: SavingsGoalCreate, token: str = Depends(oauth), db: Session = Depends(get_db)):
    return services_add_savingsgoal(
        month=data.month,
        target_amount=data.target_amount,
        user_id=get_user_of_token(token=token),
        db=db    
    )