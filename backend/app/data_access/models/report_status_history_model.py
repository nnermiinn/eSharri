
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum
from datetime import datetime, timezone

from app.data_access.connection import Base
from app.domain.entities.report_status import ReportStatus


class ReportStatusHistoryModel(Base):
    __tablename__ = "report_status_history"

    history_id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    report_id = Column(
        Integer,
        ForeignKey("problem_reports.report_id"),
        nullable=False
    )

    new_status = Column(
        Enum(ReportStatus),
        nullable=False
    )

    changed_by = Column(
        Integer,
        nullable=False
    )

    note = Column(
        String(500),
        nullable=True
    )

    changed_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
