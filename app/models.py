import uuid

from database import Base
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    public_id: Mapped[uuid.UUID] = mapped_column(unique=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)

    # 👑 aplicações que ele criou
    owned_applications: Mapped[list["Application"]] = relationship(
        back_populates="owner"
    )

    # 👥 participações
    app_users: Mapped[list["AppUser"]] = relationship(back_populates="user")


class Application(Base):
    __tablename__ = "applications"

    id: Mapped[int] = mapped_column(primary_key=True)
    public_id: Mapped[uuid.UUID] = mapped_column(unique=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String)

    # 🔗 dono
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    owner: Mapped["User"] = relationship(back_populates="owned_applications")

    # 🎭 roles da aplicação
    roles: Mapped[list["Role"]] = relationship(back_populates="application")

    # 👥 usuários na app
    app_users: Mapped[list["AppUser"]] = relationship(back_populates="application")


class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)
    public_id: Mapped[uuid.UUID] = mapped_column(unique=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String)

    # 🔗 pertence à aplicação
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"))
    application: Mapped["Application"] = relationship(back_populates="roles")

    # 🔗 vários usuários podem ter essa role
    app_users: Mapped[list["AppUser"]] = relationship(back_populates="role")


class AppUser(Base):
    __tablename__ = "app_users"

    id: Mapped[int] = mapped_column(primary_key=True)
    public_id: Mapped[uuid.UUID] = mapped_column(unique=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)

    # 🔗 usuário
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship(back_populates="app_users")

    # 🔗 aplicação
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"))
    application: Mapped["Application"] = relationship(back_populates="app_users")

    # 🎭 UMA role por usuário dentro da app
    role_id: Mapped[int] = mapped_column(ForeignKey("roles.id"))
    role: Mapped["Role"] = relationship(back_populates="app_users")
