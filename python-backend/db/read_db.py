from sqlalchemy import select

from .database import SessionLocal
from ..models.user import User


db = SessionLocal()

stmt = select(User)

result = db.execute(stmt)

users = result.scalars().all()

for user in users:
    print(user.id, user.name, user.age, user.email)

stmt = select(User).where(User.email == "aryan@example.com")

user = db.execute(stmt).scalar_one_or_none()

print(user.name)

stmt = select(User).where(User.id == 1)
user = db.execute(stmt).scalar_one_or_none()
print(user.name)

db.close()