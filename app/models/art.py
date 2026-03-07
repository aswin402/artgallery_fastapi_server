from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

class Art(Base):
    __tablename__ = "art"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    artname: Mapped[str] = mapped_column(String(100),nullable=False)
    artist: Mapped[str] = mapped_column(String(100),nullable=False)
    price: Mapped[int] = mapped_column(Integer(),nullable=False)
    image: Mapped[str | None] = mapped_column(String(255), nullable=True)
