from datetime import datetime, timezone
import uuid

from sqlalchemy import (
    Boolean,
    DateTime,
    Integer,
    JSON,
    String,
)

from sqlalchemy.orm import Mapped, mapped_column

from database.connection import Base


# =========================================================
# ANALYSIS HISTORY TABLE
# Stores completed AI engineering blueprints
# =========================================================

class AnalysisHistory(Base):
    __tablename__ = "analysis_history"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    
    user_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        index=True
    )

    session_id: Mapped[str | None] = mapped_column(
        String,
        nullable=True,
        index=True
    )

    project_idea: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    project_name: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    requirements: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    technology_stack: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    architecture: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    database: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    ui: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    frontend: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    backend: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    api: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    testing: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    security: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    devops: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )


# =========================================================
# PROJECT SESSION TABLE
# Keeps each project workspace isolated
# =========================================================

class ProjectSession(Base):
    __tablename__ = "project_sessions"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        index=True
    )

    session_id: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
        index=True,
        default=lambda: str(uuid.uuid4())
    )

    project_idea: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String,
        nullable=False,
        default="ACTIVE"
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    closed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        default=None
    )


# =========================================================
# USER TABLE
# Stores registered users
# =========================================================

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    username: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
        index=True
    )

    email: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
        index=True
    )

    hashed_password: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )