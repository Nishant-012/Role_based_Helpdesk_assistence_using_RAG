from sqlalchemy import select

from app.database import Base, SessionLocal, engine
from app.models import Role, User
from app.security import hash_password

DEMO_PASSWORD = "Password@123"  # for local testing ONLY

DEMO_USERS = [
    ("Admin User", "admin@company.com", Role.ADMIN),
    ("Hema HR", "hr@company.com", Role.HR),
    ("Mohan Manager", "manager@company.com", Role.MANAGER),
    ("Eva Employee", "employee@company.com", Role.EMPLOYEE),
]


def main():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        for full_name, email, role in DEMO_USERS:
            if db.scalar(select(User).where(User.email == email)):
                print(f"Skipped (already exists): {email}")
                continue
            db.add(
                User(
                    full_name=full_name,
                    email=email,
                    hashed_password=hash_password(DEMO_PASSWORD),
                    role=role,
                )
            )
            print(f"Created: {email} ({role.value})")
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    main()