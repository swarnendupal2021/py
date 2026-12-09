from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(primary_key=True)
    #Mapped[int] indicates the Python type
    #primary_key=True makes it the primary key.PostgreSQL automatically generates the ID because SQLAlchemy configures an integer primary key with an identity/sequence-based default.
    filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )