from fastapi import HTTPException, status
from datetime import datetime
from uuid import uuid4
from sqlalchemy.orm import Session

from app.repositories.user_repositories import UserRepository
from app.core.security import hash_password, verify_password, create_token, get_user_of_token


def service_register(name: str, last_name: str, email: str, password: str, db: Session) -> dict:
    repo = UserRepository(db)

    existing = repo.get_by_email(email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    user_data = {
        "id": str(uuid4()),
        "name": name,
        "last_name": last_name,
        "email": email,
        "hashed_password": hash_password(password=password),
        "is_active": True,
        "is_verified": False,
        "created_at": datetime.utcnow(),
    }

    repo.create(user_data)


    return {"msg": "Usuario creado correctamente"}


def service_login(email: str, password: str, db: Session):
    repo = UserRepository(db)

    existing = repo.get_by_email(email=email)
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email already not registered"
        )

    if existing.is_active != True:
        raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="User inactive"
                )

    verify_password(password=password, correct_password=existing.hashed_password)

    return {
        "access_token": create_token(user=existing),
        "token_type": "bearer",
    }


def service_me(token: str, db: Session):
    repo = UserRepository(db=db)

    user = repo.get_by_id_with_relations(
        user_id=get_user_of_token(token=token)
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not token"
        )

    return user


    


