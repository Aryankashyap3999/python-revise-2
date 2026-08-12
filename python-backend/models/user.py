from ..db.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String



class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    age: Mapped[int]
    email: Mapped[str] = mapped_column(
        String(255), unique=True, nullable=False
    )