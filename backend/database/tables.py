from datetime import datetime, timezone

from sqlalchemy import DateTime, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column

from database.connection import Base


class AnalysisHistory(Base):
    __tablename__ = "analysis_history"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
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

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )