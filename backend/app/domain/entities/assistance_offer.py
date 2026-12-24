from dataclasses import dataclass, field
from datetime import datetime, timezone

from app.domain.entities.offer_status import OfferStatus


@dataclass
class AssistanceOffer:
    provider_id: int
    report_id: int
    description: str

    offer_id: int | None = None

    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    status: OfferStatus = OfferStatus.SUBMITTED

    def __post_init__(self):
        if self.provider_id <= 0:
            raise ValueError("ID e ofruesit duhet të jetë pozitive.")

        if self.report_id <= 0:
            raise ValueError("ID e raportimit duhet të jetë pozitive.")

        if not self.description.strip():
            raise ValueError("Përshkrimi nuk mund të jetë bosh.")