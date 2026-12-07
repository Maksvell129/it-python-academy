import sqlalchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, selectinload
from sqlalchemy.orm import Session
from sqlalchemy import select, ForeignKey

from sqlalchemy import create_engine

engine = create_engine(
    "sqlite:///database.db",
    echo=True
)


class Base(DeclarativeBase):
    pass


class Worker(Base):
    __tablename__ = "workers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]


Base.metadata.create_all(engine)
