import sqlalchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, selectinload
from sqlalchemy.orm import Session
from sqlalchemy import select, ForeignKey

from sqlalchemy import create_engine

engine = create_engine(
    "sqlite:///database.db",
    echo=True
)


# postgres = "postgresql://имя_пользователя:пароль@хост:порт/имя_базы_данных?sslmode=disable"


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    email: Mapped[str]

    orders: Mapped[list["Order"]] = relationship(back_populates="user")

    def __str__(self) -> str:
        return f"{self.name}-{self.email}"


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    total: Mapped[float]

    user: Mapped["User"] = relationship(back_populates="orders")

    def __str__(self) -> str:
        return f"Order#{self.id}-{self.total}"

# with Session(engine) as session:
#     user = User(name="Ivan", email="ivan@gmail.com")
#     session.add(user)
#     session.commit()

# n + 1 запросов
with Session(engine) as session:
    statement = select(User)
    users = session.scalars(statement).all()

    for user in users:
        print(f"Заказы пользователя: {user}")

        if not user.orders:
            print("У пользователя нет заказов")
        else:
            for order in user.orders:
                print(order)


print("+++"*20)

with Session(engine) as session:
    statement = select(User).options(selectinload(User.orders))

    users = session.scalars(statement).all()

    for user in users:
        print(f"Заказы пользователя: {user}")

        if not user.orders:
            print("У пользователя нет заказов")
        else:
            for order in user.orders:
                print(order)


# with Session(engine) as session:
#     statement = select(User).where(
#         User.email == "alex@example.com"
#     )
#
#     user = session.scalar(statement)
#
#     if user:
#         print(user.id, user.name)
#     else:
#         print("Пользователь не найден")
#
#     print("Заказы: ")
#
#     for order in user.orders:
#         print(order.id, order.total)


# with Session(engine) as session:
#     statement = select(Order)
#
#     orders = session.scalars(statement).all()
#
#     for order in orders:
#         print(order, order.user)
