
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from app.data_access.connection import Base
from app.domain.entities.report_status import ReportStatus


class ProblemReportModel(Base):
    __tablename__ = "problem_reports"

    report_id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    citizen_id = Column(Integer, nullable=False)

    title = Column(String(150), nullable=False)

    description = Column(Text, nullable=False)

    category_id = Column(
        Integer,
        ForeignKey("problem_categories.category_id"),
        nullable=False
    )

    location_id = Column(
        Integer,
        ForeignKey("locations.location_id"),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    status = Column(
        Enum(ReportStatus),
        default=ReportStatus.SUBMITTED,
        nullable=False
    )
