from datetime import datetime, timezone

from sqlalchemy import Integer, Text, DateTime, ForeignKey
from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base
from backend.domain.offers.offer_status import OfferStatus


class AssistanceOfferModel(Base):

    __tablename__ = "assistance_offers"

    offer_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    provider_id: Mapped[int] = mapped_column(
        ForeignKey("users.user_id"),
        nullable=False,
        index=True
    )

    report_id: Mapped[int] = mapped_column(
        ForeignKey("problem_reports.report_id"),
        nullable=False,
        index=True
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
        nullable=False
    )

    status: Mapped[OfferStatus] = mapped_column(
        SQLEnum(
            OfferStatus,
            values_callable=lambda enum_class: [
                item.value for item in enum_class
            ],
            validate_strings=True
        ),
        default=OfferStatus.SUBMITTED,
        nullable=False
    )