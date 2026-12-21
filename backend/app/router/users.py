from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from typing import Annotated

from app.dependencies import current_user_dependency, db_dependency, require_roles
from app.models import Role, User
from app.schemas import RoleUpdate, UserOut

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserOut)
def read_me(current_user: current_user_dependency):
    """Any logged-in user can see their own profile."""
    return current_user


@router.get("/", response_model=list[UserOut])
def list_users(
    db: db_dependency,
    _: Annotated[User, Depends(require_roles(Role.HR, Role.ADMIN))],
):
    """Only HR and Admin can list all users."""
    return db.scalars(select(User).order_by(User.id)).all()


@router.patch("/{user_id}/role", response_model=UserOut)
def change_role(
    user_id: int,
    data: RoleUpdate,
    db: db_dependency,
    _: Annotated[User, Depends(require_roles(Role.ADMIN))],
):
    """Only Admin can change someone's role."""
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    user.role = data.role
    db.commit()
    db.refresh(user)
    return user