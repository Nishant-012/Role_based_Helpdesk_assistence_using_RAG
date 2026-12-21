from typing import Annotated

from fastapi import APIRouter, Depends

from app.dependencies import require_roles
from app.models import Role, User

router = APIRouter(prefix="/hr", tags=["HR"])


@router.get("/dashboard")
def hr_dashboard(
    current_user: Annotated[User, Depends(require_roles(Role.HR, Role.ADMIN))],
):
    """The protected route: only HR (and Admin) can call this."""
    return {"message": f"Welcome to the HR dashboard, {current_user.full_name}!"}