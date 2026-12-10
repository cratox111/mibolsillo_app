from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.routes import auth_route, category_route, user_route, expense_route, savingsgoal_route, dashboard_route
from app.core.db import SessionLocal
from app.services.category_services import seed_system_categories

@asynccontextmanager
async def lifespan(app: FastAPI):
    db = SessionLocal()
    try:
        seed_system_categories(db)
    finally:
        db.close()
    
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(auth_route.router)
app.include_router(user_route.router)
app.include_router(category_route.router)
app.include_router(expense_route.router)
app.include_router(savingsgoal_route.router)
app.include_router(dashboard_route.router)

@app.get('/')
async def root():
    return {'msg': 'Hola Mi Bolsillo'}