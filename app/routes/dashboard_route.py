from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.core.security import oauth, get_user_of_token
from app.services.dashboard_service import services_dashboard


router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/")
async def router_dashboard(token: str = Depends(oauth), db: Session = Depends(get_db)):
    return services_dashboard(
        user_id=get_user_of_token(token=token),
        db=db
    )