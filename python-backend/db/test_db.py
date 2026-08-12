from .database import SessionLocal
from ..models.user import User

db = SessionLocal()

user = User(
    name="Aryan",
    age=22,
    email="aryan@example.com"
)
db.add(user)
db.commit()
db.refresh(user)
print(user.id)
db.close()